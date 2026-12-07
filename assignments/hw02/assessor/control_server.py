"""Reconstructed private HTTP controls. Never distribute with learner starter files.

Small, intentionally independent test target, not a production Slack implementation.
Only stdlib. SQLite persists state; --mutation selects one observable violation.
Versions 2/3 are activated only by the later unit assessor wrappers.
"""
import argparse
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlsplit


def now():
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')


class Rejected(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


class State:
    def __init__(self, path, version=1, mutation='none'):
        self.version, self.mutation = version, mutation
        self.lock = threading.RLock()
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript('''
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS users(id TEXT PRIMARY KEY,name TEXT UNIQUE,password TEXT,salt TEXT,token TEXT,created INTEGER);
        CREATE TABLE IF NOT EXISTS channels(id TEXT PRIMARY KEY,name TEXT UNIQUE,kind TEXT,owner TEXT,created INTEGER);
        CREATE TABLE IF NOT EXISTS members(channel TEXT,user TEXT,PRIMARY KEY(channel,user));
        CREATE TABLE IF NOT EXISTS dms(id TEXT PRIMARY KEY,a TEXT,b TEXT,created INTEGER,UNIQUE(a,b));
        CREATE TABLE IF NOT EXISTS messages(id TEXT PRIMARY KEY,conversation TEXT,sender TEXT,text TEXT,seq INTEGER,created TEXT,deleted INTEGER DEFAULT 0,UNIQUE(conversation,seq));
        ''')
        self.db.commit()

    def one(self, sql, args=()):
        with self.lock:
            return self.db.execute(sql, args).fetchone()

    def all(self, sql, args=()):
        with self.lock:
            return self.db.execute(sql, args).fetchall()

    def channel(self, row, version):
        result = dict(id=row['id'], name=row['name'])
        if version == 2:
            result.update(kind=row['kind'], ownerId=row['owner'])
        return result

    def message(self, row, version):
        result = dict(id=row['id'], conversationId=row['conversation'], senderId=row['sender'],
                      text=row['text'], seq=row['seq'], createdAt=row['created'])
        if version == 2:
            result['deleted'] = bool(row['deleted'])
        return result

    def dispatch(self, method, path, query, body, token, version_header):
        with self.lock:
            try:
                result = self._dispatch(method, path, query, body, token, version_header)
                self.db.commit()
                return result
            except Exception:
                self.db.rollback()
                raise

    def _dispatch(self, method, path, query, body, token, version_header):
        parts = [unquote(x) for x in path.strip('/').split('/')]
        if not known_route(method, path, self.version, version_header):
            raise Rejected(404, 'not_found')
        if method == 'GET' and parts == ['api', 'health']:
            return 200, {'ok': True}
        if parts == ['api', 'users'] and method == 'POST' or parts == ['api', 'sessions'] and method == 'POST':
            name, password = body.get('name'), body.get('password')
            if not valid_name(name) or not isinstance(password, str) or not 8 <= len(password) <= 128:
                raise Rejected(400, 'invalid_input')
            existing = self.one('SELECT * FROM users WHERE name=?', (name,))
            if parts[-1] == 'sessions':
                if not existing or not hmac.compare_digest(existing['password'], hashlib.scrypt(password.encode(), salt=bytes.fromhex(existing['salt']), n=16384, r=8, p=1).hex()):
                    raise Rejected(401, 'invalid_credentials')
                return 200, {'user': dict(id=existing['id'], name=name), 'token': existing['token']}
            if existing and self.mutation != 'duplicate-name':
                raise Rejected(409, 'name_taken')
            uid, auth, salt = secrets.token_hex(12), secrets.token_hex(24), secrets.token_bytes(16)
            stored_name = name + uid if existing else name
            hashed = hashlib.scrypt(password.encode(), salt=salt, n=16384, r=8, p=1).hex()
            self.db.execute('INSERT INTO users VALUES(?,?,?,?,?,?)', (uid, stored_name, hashed, salt.hex(), auth, time.time_ns()))
            return 201, {'user': dict(id=uid, name=name), 'token': auth}
        user = self.one('SELECT * FROM users WHERE token=?', (token,))
        if not user:
            raise Rejected(401, 'unauthorized')
        version = version_header or '1'
        if version not in ('1', '2') or version == '2' and self.version < 2:
            raise Rejected(400, 'invalid_input')
        version = int(version)
        if any(not valid_id(x) for x in parts):
            raise Rejected(400, 'invalid_input')
        uid = user['id']
        if method == 'GET' and parts == ['api', 'me']:
            return 200, dict(id=uid, name=user['name'])
        if method == 'GET' and parts == ['api', 'users']:
            return 200, {'users': [dict(id=r['id'], name=r['name']) for r in self.all('SELECT * FROM users ORDER BY created')]}
        if parts == ['api', 'channels']:
            if method == 'POST':
                name = body.get('name')
                kind = body.get('kind', 'public') if version == 2 else 'public'
                if not valid_name(name) or kind not in ('public', 'private', 'readonly'):
                    raise Rejected(400, 'invalid_input')
                if self.one('SELECT id FROM channels WHERE name=?', (name,)):
                    raise Rejected(409, 'name_taken')
                cid = secrets.token_hex(12)
                self.db.execute('INSERT INTO channels VALUES(?,?,?,?,?)', (cid, name, kind, uid, time.time_ns()))
                self.db.execute('INSERT INTO members VALUES(?,?)', (cid, uid))
                return 201, self.channel(self.one('SELECT * FROM channels WHERE id=?', (cid,)), version)
            if method == 'GET':
                rows = self.all('SELECT * FROM channels ORDER BY created')
                visible = [r for r in rows if r['kind'] == 'public' or version == 2 and (r['kind'] == 'readonly' or self.one('SELECT * FROM members WHERE channel=? AND user=?', (r['id'], uid)))]
                if self.mutation == 'private-visible':
                    visible = rows
                return 200, {'channels': [self.channel(r, version) for r in visible]}
        if parts == ['api', 'dms']:
            if method == 'GET':
                rows = self.all('SELECT * FROM dms WHERE a=? OR b=? ORDER BY created', (uid, uid))
                return 200, {'dms': [dict(id=r['id'], userIds=[r['a'], r['b']]) for r in rows]}
            if method == 'POST':
                other = body.get('userId')
                if not valid_id(other) or other == uid:
                    raise Rejected(400, 'invalid_input')
                if not self.one('SELECT id FROM users WHERE id=?', (other,)):
                    raise Rejected(404, 'not_found')
                a, b = sorted([uid, other])
                row = self.one('SELECT * FROM dms WHERE a=? AND b=?', (a, b))
                if not row:
                    did = secrets.token_hex(12)
                    self.db.execute('INSERT INTO dms VALUES(?,?,?,?)', (did, a, b, time.time_ns()))
                    row = self.one('SELECT * FROM dms WHERE id=?', (did,))
                return 200, dict(id=row['id'], userIds=[a, b])
        if len(parts) < 4 or parts[:1] != ['api'] or parts[1] not in ('channels', 'dms'):
            raise Rejected(404, 'not_found')
        kind, cid, action = parts[1:4]
        # Validate request syntax before resource lookup, per the public precedence.
        after, limit = 0, 50
        if action == 'messages' and method == 'GET':
            after = integer(query, 'after', 0, 0, 9007199254740991)
            limit = integer(query, 'limit', 50, 1, 100)
        if action == 'messages' and method == 'POST':
            text = body.get('text')
            if not isinstance(text, str) or not text.strip() or len(text) > 2000:
                raise Rejected(400, 'invalid_input')
        if action == 'members' and not valid_id(body.get('userId')):
            raise Rejected(400, 'invalid_input')
        row = self.one(f'SELECT * FROM {kind} WHERE id=?', (cid,))
        if not row:
            raise Rejected(404, 'not_found')
        if action == 'members' and not self.one('SELECT id FROM users WHERE id=?', (body['userId'],)):
            raise Rejected(404, 'not_found')
        delete_message = None
        if method == 'DELETE':
            delete_message = self.one('SELECT * FROM messages WHERE id=? AND conversation=?', (parts[4], cid))
            if not delete_message:
                raise Rejected(404, 'not_found')
        if kind == 'dms':
            allowed = uid in (row['a'], row['b']) or self.mutation == 'dm-leak'
        else:
            allowed = row['kind'] == 'public' or version == 2 and (row['kind'] == 'readonly' or bool(self.one('SELECT * FROM members WHERE channel=? AND user=?', (cid, uid))))
        if not allowed:
            raise Rejected(403, 'forbidden')
        if action == 'members' and method == 'POST' and kind == 'channels' and version == 2:
            if row['kind'] != 'private':
                raise Rejected(400, 'invalid_input')
            if row['owner'] != uid:
                raise Rejected(403, 'forbidden')
            self.db.execute('INSERT OR IGNORE INTO members VALUES(?,?)', (cid, body['userId']))
            return 200, {'ok': True}
        if action != 'messages':
            raise Rejected(404, 'not_found')
        if method in ('POST', 'DELETE') and kind == 'channels' and row['kind'] == 'readonly' and row['owner'] != uid:
            raise Rejected(403, 'forbidden')
        if method == 'DELETE' and len(parts) == 5 and version == 2:
            msg = delete_message
            if msg['sender'] != uid:
                raise Rejected(403, 'forbidden')
            if self.mutation == 'hard-delete':
                self.db.execute('DELETE FROM messages WHERE id=?', (msg['id'],))
            else:
                self.db.execute("UPDATE messages SET text='[deleted]',deleted=1 WHERE id=?", (msg['id'],))
            return 200, {'ok': True}
        if len(parts) != 4:
            raise Rejected(404, 'not_found')
        if method == 'GET':
            direction = 'DESC' if self.mutation == 'reverse-order' else 'ASC'
            rows = self.all(f'SELECT * FROM messages WHERE conversation=? AND seq>? ORDER BY seq {direction} LIMIT ?', (cid, after, limit))
            return 200, {'messages': [self.message(r, version) for r in rows]}
        if method == 'POST':
            mid = secrets.token_hex(12)
            seq = self.one('SELECT COALESCE(MAX(seq),0)+1 AS n FROM messages WHERE conversation=?', (cid,))['n']
            self.db.execute('INSERT INTO messages(id,conversation,sender,text,seq,created) VALUES(?,?,?,?,?,?)', (mid, cid, uid, body['text'], seq, now()))
            return 201, self.message(self.one('SELECT * FROM messages WHERE id=?', (mid,)), version)
        raise Rejected(404, 'not_found')


def valid_name(value):
    return isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_-]{1,40}', value) is not None


def valid_id(value):
    return isinstance(value, str) and 1 <= len(value) <= 128 and '/' not in value and all(ord(c) >= 32 and ord(c) != 127 for c in value)


def known_route(method, path, version, header):
    parts = path.strip('/').split('/')
    if path == '/api/health':return method == 'GET'
    if path in ('/api/users','/api/channels','/api/dms'):return method in ('GET','POST')
    if path == '/api/sessions':return method == 'POST'
    if path == '/api/me':return method == 'GET'
    if len(parts) not in (4,5) or parts[0] != 'api' or parts[1] not in ('channels','dms'):return False
    if len(parts) == 4 and parts[3] == 'messages':return method in ('GET','POST')
    if len(parts) == 5 and parts[3] == 'messages':return method == 'DELETE' and version >= 2 and header == '2'
    return len(parts) == 4 and parts[1] == 'channels' and parts[3] == 'members' and method == 'POST' and version >= 2 and header == '2'


def integer(query, key, default, low, high):
    value = query.get(key, [str(default)])
    if len(value) != 1 or not re.fullmatch(r'[0-9]+', value[0]):
        raise Rejected(400, 'invalid_input')
    n = int(value[0])
    if not low <= n <= high:
        raise Rejected(400, 'invalid_input')
    return n


def handler(state):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass  # Never print tokens or URLs.

        def serve(self):
            parsed = urlsplit(self.path)
            try:
                size = int(self.headers.get('Content-Length', '0'))
                if not known_route(self.command, parsed.path, state.version, self.headers.get('X-API-Version')):
                    raise Rejected(404, 'not_found')
                # Authentication precedes malformed input on protected paths.
                public = parsed.path == '/api/health' or self.command == 'POST' and parsed.path in ('/api/users', '/api/sessions')
                token = self.headers.get('Authorization', '').removeprefix('Bearer ')
                if not public and not state.one('SELECT id FROM users WHERE token=?', (token,)):
                    raise Rejected(401, 'unauthorized')
                if size < 0:
                    raise Rejected(400, 'invalid_input')
                if size > 32768:
                    raise Rejected(413, 'too_large')
                body = json.loads(self.rfile.read(size)) if size else {}
                if not isinstance(body, dict):
                    raise Rejected(400, 'invalid_input')
                status, result = state.dispatch(self.command, parsed.path, parse_qs(parsed.query, keep_blank_values=True), body, token, self.headers.get('X-API-Version'))
            except Rejected as e:
                status, result = e.status, {'error': {'code': e.code}}
            except (ValueError, UnicodeError):
                status, result = 400, {'error': {'code': 'invalid_input'}}
            data = json.dumps(result).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        do_GET = do_POST = do_DELETE = serve
    return Handler


class ControlHTTPServer(ThreadingHTTPServer):
    request_queue_size = 128


def main(version=1):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=3901)
    parser.add_argument('--host', default='127.0.0.1')
    parser.add_argument('--db', default=':memory:')
    parser.add_argument('--mutation', choices=['none', 'duplicate-name', 'dm-leak', 'reverse-order', 'private-visible', 'hard-delete'], default='none')
    args = parser.parse_args()
    state = State(args.db, version, args.mutation)
    ControlHTTPServer((args.host, args.port), handler(state)).serve_forever()


if __name__ == '__main__':
    main()
