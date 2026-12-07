"""Private reconstructed v3 calibration target. Never copy into learner releases.

Shared SQLite and durable batches provide a bounded independent test oracle;
this intentionally small control is not a production reference architecture.
"""
import argparse
import importlib.util
import json
import os
import secrets
import sqlite3
import threading
import time
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
spec=importlib.util.spec_from_file_location('earlier_control',Path(__file__).resolve().parents[2]/'hw02/assessor/control_server.py')
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)


class State(core.State):
    def __init__(self,path,notify,mutation='none'):
        super().__init__(path,2)
        self.notify,self.notification_mutation=notify.rstrip('/'),mutation
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS outbox(id TEXT PRIMARY KEY,recipient TEXT,message TEXT,batch TEXT);
        CREATE TABLE IF NOT EXISTS batches(id TEXT PRIMARY KEY,recipient TEXT,messages TEXT,done INTEGER DEFAULT 0,lease REAL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS quota(id INTEGER PRIMARY KEY,last REAL);
        INSERT OR IGNORE INTO quota VALUES(1,0);''')
        self.db.commit()

    def dispatch(self,*args):
        with self.lock:
            try:
                self.db.execute('BEGIN IMMEDIATE')
                result=self._dispatch(*args)
                method,path,query,body,token,header=args
                if method=='POST' and path.startswith('/api/dms/') and path.endswith('/messages') and result[0]==201:
                    message=result[1]
                    dm=self.one('SELECT * FROM dms WHERE id=?',(message['conversationId'],))
                    recipient=dm['b'] if message['senderId']==dm['a'] else dm['a']
                    if self.notification_mutation=='wrong-recipient':recipient=message['senderId']
                    if self.notification_mutation!='drop-notifications':
                        for _ in range(2 if self.notification_mutation=='duplicate-delivery' else 1):
                            self.db.execute('INSERT INTO outbox VALUES(?,?,?,NULL)',(secrets.token_hex(12),recipient,message['id']))
                self.db.commit();return result
            except Exception:
                self.db.rollback();raise

    def pump(self,stop):
        while not stop.wait(.05):
            batch=None
            with self.lock:
                try:
                    self.db.execute('BEGIN IMMEDIATE')
                    epoch=time.time()
                    quota=self.one('SELECT last FROM quota WHERE id=1')['last']
                    if epoch-quota<.22:
                        self.db.rollback();continue
                    row=self.one('SELECT * FROM batches WHERE done=0 AND lease<? ORDER BY rowid LIMIT 1',(epoch,))
                    if row is None:
                        rows=self.all('SELECT * FROM outbox WHERE batch IS NULL ORDER BY rowid LIMIT 100')
                        if rows:
                            recipient=rows[0]['recipient']
                            # Separate duplicate controls into different batches, preserving payload validity.
                            chosen=[];seen=set()
                            for r in rows:
                                if r['recipient']==recipient and r['message'] not in seen:
                                    chosen.append(r);seen.add(r['message'])
                            bid=secrets.token_hex(12)
                            self.db.execute('INSERT INTO batches(id,recipient,messages) VALUES(?,?,?)',(bid,recipient,json.dumps([r['message'] for r in chosen])))
                            self.db.executemany('UPDATE outbox SET batch=? WHERE id=?',[(bid,r['id']) for r in chosen])
                            row=self.one('SELECT * FROM batches WHERE id=?',(bid,))
                    if row:
                        self.db.execute('UPDATE quota SET last=? WHERE id=1',(epoch,))
                        self.db.execute('UPDATE batches SET lease=? WHERE id=?',(epoch+10,row['id']))
                        batch=dict(row)
                    self.db.commit()
                except sqlite3.Error:
                    self.db.rollback();continue
            if not batch:continue
            payload=json.dumps(dict(id=batch['id'],userId=batch['recipient'],messageIds=json.loads(batch['messages']))).encode()
            try:
                request=urllib.request.Request(self.notify+'/notify',data=payload,headers={'Content-Type':'application/json'})
                with urllib.request.urlopen(request,timeout=5) as response:
                    accepted=response.status==202
            except OSError:
                accepted=False
            with self.lock:
                self.db.execute('UPDATE batches SET done=?,lease=? WHERE id=?',(1 if accepted else 0,time.time()+1,batch['id']))
                self.db.commit()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port',type=int,default=3901)
    p.add_argument('--db',required=True)
    p.add_argument('--notify',required=True)
    p.add_argument('--host',default='127.0.0.1')
    p.add_argument('--mutation',choices=['none','drop-notifications','wrong-recipient','duplicate-delivery'],default='none')
    args=p.parse_args()
    state=State(args.db,args.notify,args.mutation)
    stop=threading.Event()
    threading.Thread(target=state.pump,args=(stop,),daemon=True).start()
    try:core.ControlHTTPServer((args.host,args.port),core.handler(state)).serve_forever()
    finally:stop.set()


if __name__=='__main__':main()
