"""Private claim-derived checks against a running HW1 server; flaws should fail."""
import argparse
import json
import secrets
import urllib.error
import urllib.request
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--base',required=True)
args=p.parse_args()
results=[]
def call(method,path,body=None,token=None):
    headers={'Content-Type':'application/json'}
    if token:headers['Authorization']='Bearer '+token
    request=urllib.request.Request(args.base.rstrip('/')+'/api'+path,data=json.dumps(body).encode() if body is not None else None,headers=headers,method=method)
    try:
        with urllib.request.urlopen(request,timeout=5) as r:return r.status,json.load(r)
    except urllib.error.HTTPError as e:return e.code,json.load(e)
def check(name,actual,expected):results.append(dict(claim=name,result='pass' if actual==expected else 'fail'))
prefix=secrets.token_hex(6)
_,a=call('POST','/users',{'name':'a'+prefix,'password':'password1'})
_,b=call('POST','/users',{'name':'b'+prefix,'password':'password1'})
_,c=call('POST','/channels',{'name':'c'+prefix},a['token'])
path='/channels/'+str(c['id'])
check('2 nonmembers cannot read',call('GET',path+'/messages',token=b['token'])[0],403)
check('2 nonmembers cannot post',call('POST',path+'/messages',{'text':'should be rejected'},b['token'])[0],403)
call('POST',path+'/join',{},b['token'])
_,m1=call('POST',path+'/messages',{'text':'first'},a['token'])
_,m2=call('POST',path+'/messages',{'text':'second'},a['token'])
page=call('GET',path+'/messages',token=b['token'])[1]
check('3 history posting order',[m['id'] for m in page],sorted(m['id'] for m in page))
check('5 own messages not unread',call('GET',path+'/unread',token=a['token'])[1]['count'],0)
call('POST',path+'/read',{'messageId':m2['id']},a['token'])
check('5 reader isolation',call('GET',path+'/unread',token=b['token'])[1]['count'],2)
check('5 invalid read marker',call('POST',path+'/read',{'messageId':m2['id']+1000000},a['token'])[0],400)
for result in results:print(json.dumps(result))
raise SystemExit(1 if any(r['result']=='fail' for r in results) else 0)
