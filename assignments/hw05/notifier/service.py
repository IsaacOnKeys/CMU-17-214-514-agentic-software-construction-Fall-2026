"""Reconstructed notification service; stdlib, durable receipts, shared rolling quota."""
import argparse
import json
import os
import sqlite3
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')


class Notifier:
    def __init__(self, path, plan=None, key=None, start=None):
        self.lock = threading.RLock()
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript('''PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS received(seq INTEGER PRIMARY KEY AUTOINCREMENT,id TEXT UNIQUE,user_id TEXT,message_ids TEXT,accepted TEXT,delivered TEXT,epoch REAL);
        CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY AUTOINCREMENT,time TEXT,kind TEXT,details TEXT);
        CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY,value TEXT);''')
        stored = self.db.execute("SELECT value FROM meta WHERE key='start'").fetchone()
        self.start = float(stored['value']) if stored else (start if start is not None else time.time())
        if not stored:
            self.db.execute('INSERT INTO meta VALUES(?,?)', ('start', str(self.start)))
            self.db.commit()
        self.plan, self.key = plan or [], key

    def event(self, kind, details):
        self.db.execute('INSERT INTO events(time,kind,details) VALUES(?,?,?)', (stamp(), kind, json.dumps(details)))

    def mode(self):
        elapsed = time.time() - self.start
        return next((e for e in self.plan if e['startSec'] <= elapsed < e['startSec'] + e['durationSec']), None)

    def handle(self, method, path, query, body):
        delay = 0
        with self.lock:
            if self.key:
                prefix = '/' + self.key
                if not path.startswith(prefix + '/'):
                    return 404, {'error': 'not_found'}, {}, 0
                path = path[len(prefix):]
            if method == 'GET' and path == '/health':
                return 200, {'ok': True}, {}, 0
            if method == 'POST' and path == '/notify':
                nid, user, messages = (body.get(k) for k in ('id', 'userId', 'messageIds'))
                if not isinstance(nid, str) or not 1 <= len(nid) <= 128 or not isinstance(user, str) or not 1 <= len(user) <= 128 or not isinstance(messages, list) or not 1 <= len(messages) <= 100 or any(not isinstance(m, str) or not 1 <= len(m) <= 128 for m in messages) or len(set(messages)) != len(messages):
                    return 400, {'error': 'invalid_input'}, {}, 0
                previous = self.db.execute('SELECT * FROM received WHERE id=?', (nid,)).fetchone()
                if previous:
                    if previous['user_id'] != user or json.loads(previous['message_ids']) != messages:
                        return 409, {'error': 'id_conflict'}, {}, 0
                    self.event('duplicate', {'id': nid})
                    self.db.commit()
                    return 202, {'id': nid, 'accepted': True}, {}, 0
                epoch = time.time()
                recent = self.db.execute('SELECT COUNT(*) AS n FROM received WHERE epoch>?', (epoch - 1,)).fetchone()['n']
                if recent >= 5:
                    self.event('rate_limited', {'id': nid})
                    self.db.commit()
                    return 429, {'error': 'rate_limited'}, {'Retry-After': '1'}, 0
                fault = self.mode()
                if fault and fault['mode'] == 'error':
                    self.event('failed', {'id': nid, 'userId': user, 'messageIds': messages, 'mode': 'error'})
                    self.db.commit()
                    return 503, {'error': 'unavailable'}, {'Retry-After': '1'}, 0
                accepted = stamp()
                delivered = None if fault and fault['mode'] in ('silent', 'latency') else accepted
                self.db.execute('INSERT INTO received(id,user_id,message_ids,accepted,delivered,epoch) VALUES(?,?,?,?,?,?)', (nid, user, json.dumps(messages), accepted, delivered, epoch))
                self.event('accepted', {'id': nid, 'userId': user, 'messageIds': messages, 'mode': fault['mode'] if fault else 'healthy'})
                if fault and fault['mode'] == 'latency':
                    delay = fault.get('delaySec', 3)
                elif delivered:
                    self.event('delivered', {'id': nid})
                self.db.commit()
                return 202, {'id': nid, 'accepted': True}, {}, delay
            if method == 'GET' and path == '/received' and not self.key:
                try:
                    after = int(query.get('after', ['0'])[0])
                    if after < 0: raise ValueError()
                except ValueError:
                    return 400, {'error': 'invalid_input'}, {}, 0
                rows = self.db.execute('SELECT * FROM received WHERE seq>? ORDER BY seq', (after,)).fetchall()
                return 200, {'received': [receipt(r) for r in rows]}, {}, 0
            if method == 'GET' and path == '/deliveries' and self.key:
                ids = query.get('id', [])
                if not ids or len(ids) > 100:
                    return 400, {'error': 'invalid_input'}, {}, 0
                rows = [self.db.execute('SELECT * FROM received WHERE id=?', (nid,)).fetchone() for nid in ids]
                return 200, {'deliveries': [receipt(r) for r in rows if r]}, {}, 0
            if method == 'GET' and path == ('/status' if self.key else '/stats'):
                counts = {r['kind']: r['n'] for r in self.db.execute('SELECT kind,COUNT(*) AS n FROM events GROUP BY kind')}
                result = dict(accepted=self.db.execute('SELECT COUNT(*) AS n FROM received').fetchone()['n'], delivered=self.db.execute('SELECT COUNT(*) AS n FROM received WHERE delivered IS NOT NULL').fetchone()['n'], duplicates=counts.get('duplicate', 0), rateLimited=counts.get('rate_limited', 0), failed=counts.get('failed', 0), acks=counts.get('ack', 0))
                return 200, result, {}, 0
            if method == 'POST' and path == '/ack' and self.key:
                if not all(isinstance(body.get(k), str) and body[k] for k in ('requestId', 'observedAt', 'symptom')):
                    return 400, {'error': 'invalid_input'}, {}, 0
                try:
                    observed = datetime.fromisoformat(body['observedAt'].replace('Z', '+00:00'))
                    if observed.tzinfo is None:raise ValueError()
                except ValueError:
                    return 400, {'error': 'invalid_input'}, {}, 0
                if len(json.dumps(body)) > 8192:
                    return 400, {'error': 'invalid_input'}, {}, 0
                ack_id = str(self.db.execute('SELECT COALESCE(MAX(seq),0)+1 AS n FROM events').fetchone()['n'])
                self.event('ack', {**body, 'ackId': ack_id})
                self.db.commit()
                return 202, {'ackId': ack_id, 'receivedAt': stamp()}, {}, 0
            return 404, {'error': 'not_found'}, {}, 0

    def delayed_delivery(self, nid):
        with self.lock:
            self.db.execute('UPDATE received SET delivered=? WHERE id=? AND delivered IS NULL', (stamp(), nid))
            self.event('delivered', {'id': nid})
            self.db.commit()


def receipt(row):
    return dict(seq=row['seq'], id=row['id'], userId=row['user_id'], messageIds=json.loads(row['message_ids']), acceptedAt=row['accepted'], deliveredAt=row['delivered'])


def handler(service):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass  # The keyed URL must never reach stdout/access logs.

        def serve(self):
            parsed = urlsplit(self.path)
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if size > 32768:
                    status, payload, headers, delay = 413, {'error': 'too_large'}, {}, 0
                else:
                    body = json.loads(self.rfile.read(size)) if size else {}
                    if not isinstance(body, dict): raise ValueError()
                    status, payload, headers, delay = service.handle(self.command, parsed.path, parse_qs(parsed.query, keep_blank_values=True), body)
                if delay:
                    time.sleep(delay)
                    service.delayed_delivery(body['id'])
            except (ValueError, UnicodeError):
                status, payload, headers = 400, {'error': 'invalid_input'}, {}
            encoded = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(encoded)))
            for name, value in headers.items():
                self.send_header(name, value)
            self.end_headers()
            try:
                self.wfile.write(encoded)
            except (BrokenPipeError, ConnectionResetError):
                pass  # An ambiguous client timeout must not erase the retained receipt.
        do_GET = do_POST = serve
    return Handler


def main(operating=False):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--host', default='127.0.0.1')
    p.add_argument('--port', type=int, default=3905)
    p.add_argument('--db', default='notifier.sqlite')
    p.add_argument('--plan', help='Assessor-only JSON plan, never copy to learner artifacts')
    p.add_argument('--start-epoch', type=float)
    args = p.parse_args()
    key = os.environ.get('NOTIFIER_KEY') if operating else None
    if operating and (not key or len(key) < 24 or '/' in key):
        p.error('Set NOTIFIER_KEY to a secret random URL-safe value of at least 24 characters; do not print it.')
    with open(args.plan, encoding='utf-8') if args.plan else open(os.devnull) as f:
        plan = json.load(f) if args.plan else []
    if any(e.get('mode') not in ('latency', 'error', 'silent') or e.get('startSec', -1) < 0 or e.get('durationSec', 0) <= 0 or not 0 <= e.get('delaySec', 3) <= 30 for e in plan):
        p.error('Invalid fault plan')
    service = Notifier(args.db, plan, key, args.start_epoch)
    ThreadingHTTPServer((args.host, args.port), handler(service)).serve_forever()


if __name__ == '__main__':
    main()
