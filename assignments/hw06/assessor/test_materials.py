"""Authoring checks for the six reconstructed packages, not learner completion.

Run from the course root: python assignments/hw06/assessor/test_materials.py
"""
import contextlib
import importlib.util
import json
import os
import secrets
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]


def load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


core=load('core','hw02/assessor/control_server.py')
api=load('checks','hw02/assessor/check_api.py')
notify=load('notify','hw05/notifier/service.py')
scaled=load('scaled','hw05/assessor/control_server.py')
evaluate=load('evaluate','hw04/tools/evaluate.py')


@contextlib.contextmanager
def server(state,handler):
    service=core.ControlHTTPServer(('127.0.0.1',0),handler(state))
    thread=threading.Thread(target=service.serve_forever,daemon=True);thread.start()
    try:yield f'http://127.0.0.1:{service.server_port}'
    finally:service.shutdown();service.server_close();thread.join()


def request(base,path,body=None,method=None):
    value=json.dumps(body).encode() if body is not None else None
    req=urllib.request.Request(base+path,data=value,headers={'Content-Type':'application/json'},method=method)
    try:
        with urllib.request.urlopen(req,timeout=5) as response:return response.status,json.load(response)
    except urllib.error.HTTPError as error:
        with error:return error.code,json.load(error)


class CoreControls(unittest.TestCase):
    def test_v1_correct_and_each_broken_control(self):
        for mutation in ('none','duplicate-name','dm-leak','reverse-order'):
            with self.subTest(mutation=mutation):
                state=core.State(':memory:',1,mutation)
                with server(state,core.handler) as base:
                    results=api.Checks(base).run()
                    self.assertEqual(all(r['result']=='pass' for r in results),mutation=='none')
                state.db.close()

    def test_v2_correct_and_new_mutations(self):
        for mutation in ('none','private-visible','hard-delete'):
            with self.subTest(mutation=mutation):
                state=core.State(':memory:',2,mutation)
                with server(state,core.handler) as base:
                    results=api.Checks(base).run(2)
                    self.assertEqual(all(r['result']=='pass' for r in results),mutation=='none')
                state.db.close()

    def test_restart_preserves_session_and_messages(self):
        with tempfile.TemporaryDirectory() as temp:
            path=str(Path(temp)/'state.sqlite')
            state=core.State(path)
            with server(state,core.handler) as base:
                checks=api.Checks(base)
                _,u=checks.call('POST','/api/users',dict(name='restart',password='password1'))
                _,c=checks.call('POST','/api/channels',dict(name='restart'),u['token'])
                _,m=checks.call('POST','/api/channels/'+c['id']+'/messages',dict(text='durable'),u['token'])
            state.db.close()
            state=core.State(path)
            with server(state,core.handler) as base:
                checks=api.Checks(base)
                self.assertEqual(checks.call('GET','/api/me',token=u['token'])[1],u['user'])
                self.assertEqual(checks.call('GET','/api/channels/'+c['id']+'/messages',token=u['token'])[1]['messages'],[m])
            state.db.close()

    def test_rejected_mutation_no_effect_and_auth_precedence(self):
        state=core.State(':memory:')
        with server(state,core.handler) as base:
            c=api.Checks(base)
            self.assertEqual(c.call('POST','/api/channels/nonexistent/messages',dict(text=''))[0],401)
            _,u=c.call('POST','/api/users',dict(name='boundary',password='password1'))
            self.assertEqual(c.call('POST','/api/channels/nonexistent/messages',dict(text=''),u['token'])[0],400)
            self.assertEqual(state.one('SELECT COUNT(*) AS n FROM messages')['n'],0)
        state.db.close()


class NotificationProtocol(unittest.TestCase):
    def test_idempotence_conflict_quota_and_restart(self):
        with tempfile.TemporaryDirectory() as temp:
            path=str(Path(temp)/'notify.sqlite')
            state=notify.Notifier(path)
            with server(state,notify.handler) as base:
                body=dict(id='one',userId='u',messageIds=['m'])
                self.assertEqual(request(base,'/notify',body)[0],202)
                self.assertEqual(request(base,'/notify',body)[0],202)
                self.assertEqual(request(base,'/notify',{**body,'userId':'other'})[0],409)
                for i in range(4):self.assertEqual(request(base,'/notify',{**body,'id':str(i)})[0],202)
                self.assertEqual(request(base,'/notify',{**body,'id':'sixth'})[0],429)
                stats=request(base,'/stats')[1]
                self.assertEqual((stats['accepted'],stats['delivered'],stats['duplicates'],stats['rateLimited']),(5,5,1,1))
            state.db.close()
            state=notify.Notifier(path)
            with server(state,notify.handler) as base:
                self.assertEqual(len(request(base,'/received')[1]['received']),5)
                self.assertEqual(request(base,'/notify',body)[0],202)
            state.db.close()

    def test_error_fault_records_failure_without_acceptance(self):
        state=notify.Notifier(':memory:',[dict(startSec=0,durationSec=60,mode='error')])
        with server(state,notify.handler) as base:
            self.assertEqual(request(base,'/notify',dict(id='x',userId='u',messageIds=['m']))[0],503)
            stats=request(base,'/stats')[1];self.assertEqual((stats['failed'],stats['accepted']),(1,0))
        state.db.close()

    def test_silent_fault_and_keyed_observation(self):
        key='unit-test-'+secrets.token_urlsafe(24)
        state=notify.Notifier(':memory:',[dict(startSec=0,durationSec=60,mode='silent')],key)
        with server(state,notify.handler) as base:
            self.assertEqual(request(base,'/notify',dict(id='x',userId='u',messageIds=['m']))[0],404)
            self.assertEqual(request(base,'/'+key+'/notify',dict(id='x',userId='u',messageIds=['m']))[0],202)
            self.assertEqual(request(base,'/'+key+'/received')[0],404)
            receipt=request(base,'/'+key+'/deliveries?id=x')[1]['deliveries'][0]
            self.assertIsNone(receipt['deliveredAt'])
            self.assertEqual(request(base,'/'+key+'/ack',dict(requestId='r',observedAt=notify.stamp(),symptom='missing receipt'))[0],202)
            self.assertEqual(request(base,'/'+key+'/status')[1]['acks'],1)
        state.db.close()

    def test_latency_delivers_after_delay_and_retries_deduplicate(self):
        state=notify.Notifier(':memory:',[dict(startSec=0,durationSec=60,mode='latency',delaySec=.1)])
        with server(state,notify.handler) as base:
            before=time.monotonic();body=dict(id='x',userId='u',messageIds=['m'])
            self.assertEqual(request(base,'/notify',body)[0],202)
            self.assertGreaterEqual(time.monotonic()-before,.1)
            self.assertIsNotNone(request(base,'/received')[1]['received'][0]['deliveredAt'])
            self.assertEqual(request(base,'/notify',body)[0],202)
            self.assertEqual(len(request(base,'/received')[1]['received']),1)
        state.db.close()

    def test_bad_payload_is_rejected(self):
        state=notify.Notifier(':memory:')
        with server(state,notify.handler) as base:
            for body in ({},dict(id='x',userId='u',messageIds=[]),dict(id='x',userId='u',messageIds=['m','m'])):
                self.assertEqual(request(base,'/notify',body)[0],400)
        state.db.close()


class DistributedControls(unittest.TestCase):
    def test_all_notification_controls(self):
        for mutation in ('none','drop-notifications','wrong-recipient','duplicate-delivery'):
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as temp:
                service=notify.Notifier(':memory:')
                with server(service,notify.handler) as notify_base:
                    state=scaled.State(str(Path(temp)/'app.sqlite'),notify_base,mutation)
                    stop=threading.Event();worker=threading.Thread(target=state.pump,args=(stop,),daemon=True);worker.start()
                    try:
                        with server(state,core.handler) as base:
                            c=api.Checks(base)
                            _,a=c.call('POST','/api/users',dict(name='sender',password='password1'))
                            _,b=c.call('POST','/api/users',dict(name='recipient',password='password1'))
                            _,dm=c.call('POST','/api/dms',dict(userId=b['user']['id']),a['token'])
                            _,m=c.call('POST','/api/dms/'+dm['id']+'/messages',dict(text='hello'),a['token'])
                            time.sleep(.8)
                            received=request(notify_base,'/received')[1]['received']
                            pairs=[(mid,r['userId']) for r in received for mid in r['messageIds']]
                            expected=[(m['id'],b['user']['id'])]
                            self.assertEqual(pairs==expected,mutation=='none')
                    finally:stop.set();worker.join(6);state.db.close()
                service.db.close()

    def test_pending_dm_recovers_after_service_outage(self):
        service=notify.Notifier(':memory:',[dict(startSec=0,durationSec=60,mode='error')])
        with tempfile.TemporaryDirectory() as temp,server(service,notify.handler) as notify_base:
            path=str(Path(temp)/'app.sqlite');state=scaled.State(path,notify_base)
            with server(state,core.handler) as base:
                c=api.Checks(base)
                _,a=c.call('POST','/api/users',dict(name='a',password='password1'))
                _,b=c.call('POST','/api/users',dict(name='b',password='password1'))
                _,dm=c.call('POST','/api/dms',dict(userId=b['user']['id']),a['token'])
                status,m=c.call('POST','/api/dms/'+dm['id']+'/messages',dict(text='retained'),a['token'])
                self.assertEqual(status,201)
            state.db.close()
            state=scaled.State(path,notify_base)
            service.plan=[]
            stop=threading.Event();worker=threading.Thread(target=state.pump,args=(stop,),daemon=True);worker.start()
            try:
                time.sleep(.8)
                self.assertEqual(request(notify_base,'/received')[1]['received'][0]['messageIds'],[m['id']])
            finally:stop.set();worker.join(6);state.db.close()
        service.db.close()


class MaterialTools(unittest.TestCase):
    def test_short_load_and_traffic_smokes_are_ineligible_for_acceptance(self):
        state=core.State(':memory:')
        def with_upstream(s):
            parent=core.handler(s)
            class Upstream(parent):
                def end_headers(self):
                    self.send_header('X-Upstream','127.0.0.1:synthetic-test-upstream')
                    super().end_headers()
            return Upstream
        with tempfile.TemporaryDirectory() as temp,server(state,with_upstream) as base:
            output=Path(temp)/'load.json'
            env={**os.environ,'BASE_URL':base}
            run=subprocess.run(['node',str(ROOT/'hw05/load/scaling.mjs'),'--replicas','1','--seconds','.1','--warmup','0','--output',str(output)],env=env,capture_output=True,text=True,timeout=30)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            self.assertFalse(json.loads(output.read_text())['acceptanceEligible'])
            run=subprocess.run(['node',str(ROOT/'hw06/load/traffic.mjs')],env={**env,'TRAFFIC_SECONDS':'.1'},capture_output=True,text=True,timeout=30)
            self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            events=[json.loads(line) for line in run.stdout.splitlines()]
            self.assertEqual(events[0]['event'],'start');self.assertFalse(events[0]['acceptanceEligible'])
            self.assertEqual(events[-1]['event'],'stop');self.assertGreaterEqual(events[-1]['posted'],1)
        state.db.close()

    def test_release_freezes_committed_policies_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            unit=Path(temp)/'unit';(unit/'tools').mkdir(parents=True)
            shutil.copyfile(ROOT/'hw02/tools/release.py',unit/'tools/release.py')
            (unit/'README.md').write_text('Synthetic release-tool fixture, not an assignment release')
            repo=Path(temp)/'learner';repo.mkdir()
            for args in (['init'],['config','user.name','Material Test'],['config','user.email','materials@example.invalid']):
                subprocess.run(['git','-C',str(repo),*args],check=True,capture_output=True)
            policy=repo/'POLICY.md';policy.write_text('Frozen synthetic policy')
            subprocess.run(['git','-C',str(repo),'add','.'],check=True,capture_output=True)
            subprocess.run(['git','-C',str(repo),'commit','-m','Fixture'],check=True,capture_output=True)
            command=[sys.executable,str(unit/'tools/release.py'),'--repo',str(repo),'--baseline','HEAD','--checkpoint','--policy',str(policy)]
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            manifest=json.loads((unit/'checkpoint-manifest.json').read_text())
            self.assertEqual(manifest['status'],'FROZEN');self.assertIn('POLICY.md',manifest['policies'])
            self.assertNotEqual(subprocess.run(command,capture_output=True).returncode,0)

    def test_generated_v1_client_transport_and_assertions(self):
        with tempfile.TemporaryDirectory() as temp:
            replay=Path(temp)/'capability.json';output=Path(temp)/'ta-client'
            # Transport-only fixtures, explicitly not a real learner capability specification.
            replay.write_text(json.dumps(dict(capabilities=['unseen','recent-activity'],steps=[dict(name='fixture me',path='/api/me',token='${owner}',status=200,nonempty=['id'])])))
            command=[sys.executable,str(ROOT/'hw03/tools/build_v1_client.py'),'--capability-replay',str(replay),'--output',str(output)]
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            state=core.State(':memory:')
            with server(state,core.handler) as base:
                run=subprocess.run(['node',str(output/'client.mjs'),'--base',base],capture_output=True,text=True)
                self.assertEqual(run.returncode,0,run.stdout+run.stderr)
            state.db.close()
            self.assertNotEqual(subprocess.run(command,capture_output=True).returncode,0)

    def test_health_wait_rejects_wrong_commit(self):
        from http.server import BaseHTTPRequestHandler
        class Health(BaseHTTPRequestHandler):
            def log_message(self,*_):pass
            def do_GET(self):
                self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(b'{"ok":true,"x_commit":"actual"}')
        with server(None,lambda _:Health) as base:
            command=[sys.executable,str(ROOT/'hw06/deploy/wait_health.py'),'--url',base+'/api/health','--timeout','.05','--commit']
            self.assertEqual(subprocess.run(command+['actual'],capture_output=True).returncode,0)
            self.assertEqual(subprocess.run(command+['wrong'],capture_output=True).returncode,1)

    def test_clean_copy_scope_boundaries(self):
        self.assertTrue(evaluate.allowed_source('core/src/main/java/hudson/XmlFile.java'))
        self.assertTrue(evaluate.allowed_source('core/src/main/java/jenkins/util/xstream/NewHelper.java'))
        self.assertFalse(evaluate.allowed_source('core/src/main/java/jenkins/model/Jenkins.java'))
        self.assertTrue(evaluate.allowed_source('core/src/main/java/hudson/util/NewPersistenceHelper.java','A'))
        self.assertFalse(evaluate.allowed_source('core/src/main/java/hudson/util/ExistingUnrelatedClass.java','M'))
        self.assertTrue(evaluate.allowed_test('core/src/test/java/hudson/NewCharacterizationTest.java'))
        self.assertFalse(evaluate.allowed_test('test/src/test/resources/META-INF/services/config'))
        self.assertFalse(evaluate.allowed_test('core/src/test/resources/junit-platform.properties'))

    def test_scaling_comparator_rejects_short_or_non_scaling_trials(self):
        with tempfile.TemporaryDirectory() as temp:
            files=[]
            for n in (1,2,4):
                for repeat in range(3):
                    path=Path(temp)/f'{n}-{repeat}.json';files.append(str(path))
                    path.write_text(json.dumps(dict(replicas=n,requestsPerSecond=n*100,acceptanceEligible=True,distributionPass=True,errorRate=0,configuration={'fixed':True})))
            command=[sys.executable,str(ROOT/'hw05/load/compare.py'),*files]
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,0)
            row=json.loads(Path(files[0]).read_text());row['acceptanceEligible']=False;Path(files[0]).write_text(json.dumps(row))
            self.assertEqual(subprocess.run(command,capture_output=True).returncode,1)


if __name__=='__main__':unittest.main(verbosity=2)
