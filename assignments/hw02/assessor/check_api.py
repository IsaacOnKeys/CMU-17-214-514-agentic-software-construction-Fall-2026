"""Independent reconstructed core checks; emits public requirement findings only."""
import argparse
import json
import secrets
import urllib.error
import urllib.request


class Checks:
    def __init__(self, base):
        self.base, self.results = base.rstrip('/'), []

    def call(self, method, path, body=None, token=None, version=None):
        headers = {'Content-Type':'application/json'}
        if token:
            headers['Authorization'] = 'Bearer '+token
        if version:
            headers['X-API-Version'] = str(version)
        request = urllib.request.Request(self.base+path, data=json.dumps(body).encode() if body is not None else None, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                return response.status, json.load(response)
        except urllib.error.HTTPError as error:
            with error:
                return error.code, json.load(error)

    def check(self, name, actual, expected):
        passed = actual == expected
        self.results.append(dict(requirement=name, result='pass' if passed else 'fail'))
        return passed

    def run(self, version=1):
        prefix = secrets.token_hex(8)
        self.check('v1 health', self.call('GET','/api/health'), (200,{'ok':True}))
        self.check('v1 authentication', self.call('GET','/api/me')[0], 401)
        users=[]
        for letter in 'abc':
            response, data=self.call('POST','/api/users',dict(name=letter+prefix,password='password1'))
            self.check('v1 signup '+letter,response,201)
            if response!=201:
                return self.results
            users.append(data)
        a,b,c=users
        self.check('v1 atomic unique username',self.call('POST','/api/users',dict(name='a'+prefix,password='password1'))[0],409)
        self.check('v1 wrong password',self.call('POST','/api/sessions',dict(name='a'+prefix,password='wrong-password'))[0],401)
        self.check('v1 token identity',self.call('GET','/api/me',token=a['token'])[1],a['user'])
        _,channel=self.call('POST','/api/channels',dict(name='c'+prefix),a['token'])
        path='/api/channels/'+channel['id']+'/messages'
        first=self.call('POST',path,{'text':' first '},a['token'])[1]
        second=self.call('POST',path,{'text':'second'},b['token'])[1]
        self.check('v1 exact text',first['text'],' first ')
        self.check('v1 increasing seq',second['seq']>first['seq'],True)
        self.check('v1 ordered page',[m['id'] for m in self.call('GET',path,token=b['token'])[1]['messages']],[first['id'],second['id']])
        self.check('v1 exclusive pagination',[m['id'] for m in self.call('GET',path+'?after='+str(first['seq'])+'&limit=1',token=b['token'])[1]['messages']],[second['id']])
        self.check('v1 invalid query',self.call('GET',path+'?limit=0',token=a['token'])[0],400)
        self.check('v1 invalid body',self.call('POST',path,{'text':' '},a['token'])[0],400)
        _,dm=self.call('POST','/api/dms',{'userId':b['user']['id']},a['token'])
        other=self.call('POST','/api/dms',{'userId':a['user']['id']},b['token'])[1]
        self.check('v1 symmetric DM identity',other,dm)
        self.check('v1 DM privacy',self.call('GET','/api/dms/'+dm['id']+'/messages',token=c['token'])[0],403)
        self.check('v1 DM listing privacy',self.call('GET','/api/dms',token=c['token'])[1],{'dms':[]})
        self.check('v1 no self DM',self.call('POST','/api/dms',{'userId':a['user']['id']},a['token'])[0],400)
        if version>=2:
            _,private=self.call('POST','/api/channels',dict(name='p'+prefix,kind='private'),a['token'],2)
            listed=self.call('GET','/api/channels',token=b['token'],version=2)[1]['channels']
            self.check('v2 private listing',private['id'] not in [r['id'] for r in listed],True)
            self.check('v1 hides new kinds',private['id'] not in [r['id'] for r in self.call('GET','/api/channels',token=a['token'])[1]['channels']],True)
            self.check('v2 private authorization',self.call('GET','/api/channels/'+private['id']+'/messages',token=b['token'],version=2)[0],403)
            self.check('v2 membership',self.call('POST','/api/channels/'+private['id']+'/members',{'userId':b['user']['id']},a['token'],2)[0],200)
            self.check('v2 member may read',self.call('GET','/api/channels/'+private['id']+'/messages',token=b['token'],version=2)[0],200)
            self.check('v2 deletion authorization',self.call('DELETE',path+'/'+first['id'],token=b['token'],version=2)[0],403)
            self.check('v2 deletion',self.call('DELETE',path+'/'+first['id'],token=a['token'],version=2)[0],200)
            page=self.call('GET',path,token=a['token'],version=2)[1]['messages']
            tomb=next((m for m in page if m['id']==first['id']),{})
            self.check('v2 tombstone stable seq',(tomb.get('text'),tomb.get('seq'),tomb.get('deleted')),('[deleted]',first['seq'],True))
            self.check('v1 sees tombstone',any(m['id']==first['id'] and m['text']=='[deleted]' for m in self.call('GET',path,token=a['token'])[1]['messages']),True)
            _,readonly=self.call('POST','/api/channels',dict(name='r'+prefix,kind='readonly'),a['token'],2)
            self.check('v2 readonly posting',self.call('POST','/api/channels/'+readonly['id']+'/messages',{'text':'no'},b['token'],2)[0],403)
        return self.results


def main(version=1):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',required=True)
    args=p.parse_args()
    checks=Checks(args.base)
    try:
        checks.run(version)
    except (OSError,ValueError,KeyError,TypeError):
        checks.results.append(dict(requirement='contract setup/response schema',result='fail'))
    for row in checks.results:
        print(json.dumps(row))
    raise SystemExit(1 if any(r['result']=='fail' for r in checks.results) else 0)


if __name__=='__main__':
    main()
