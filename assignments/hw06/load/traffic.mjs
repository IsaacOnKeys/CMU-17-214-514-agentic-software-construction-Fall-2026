// Reconstructed operational user; freeze and run unchanged in deployed stack.
import {randomUUID} from 'node:crypto';
const base=(process.env.BASE_URL??'http://api:3001').replace(/\/$/,'');
const duration=Number(process.env.TRAFFIC_SECONDS??12600),interval=2000;
if(!Number.isFinite(duration)||duration<=0)throw Error('Invalid TRAFFIC_SECONDS');
const run=randomUUID().replaceAll('-','');
let failures=0,posted=0;
async function call(path,method,body,token){
 const r=await fetch(base+path,{method,headers:{'Content-Type':'application/json',...(token?{Authorization:'Bearer '+token}:{})},body:body===undefined?undefined:JSON.stringify(body),signal:AbortSignal.timeout(10000)});
 if(!r.ok)throw Error(`HTTP ${r.status}`);return r.json();
}
const log=entry=>console.log(JSON.stringify({time:new Date().toISOString(),run,...entry}));
let a,b,dm;
for(let attempt=0;attempt<30;attempt++){
 try{
  a=await call('/api/users','POST',{name:'a_'+run+'_'+attempt,password:'traffic-password1'});
  b=await call('/api/users','POST',{name:'b_'+run+'_'+attempt,password:'traffic-password1'});
  dm=await call('/api/dms','POST',{userId:b.user.id},a.token);break;
 }catch{if(attempt===29)throw Error('Traffic setup failed; see service health without logging credentialed URLs');await new Promise(r=>setTimeout(r,2000));}
}
log({event:'start',duration,acceptanceEligible:duration>=12600,conversationId:dm.id,senderId:a.user.id,recipientId:b.user.id});
const start=performance.now(),end=start+duration*1000;
while(performance.now()<end){
 const begun=performance.now(),requestId=randomUUID();
 try{
  const m=await call('/api/dms/'+encodeURIComponent(dm.id)+'/messages','POST',{text:'operating-'+posted+'-'+requestId},a.token);
  posted++;log({event:'dm_accepted',requestId,messageId:m.id,seq:m.seq});
  const page=await call('/api/dms/'+encodeURIComponent(dm.id)+'/messages?after='+Math.max(0,m.seq-1)+'&limit=1','GET',undefined,b.token);
  if(page.messages[0]?.id!==m.id)throw Error('DM read-after-write violated');
 }catch(e){failures++;log({event:'request_failed',requestId,detail:e.message});}
 await new Promise(r=>setTimeout(r,Math.min(Math.max(0,interval-(performance.now()-begun)),Math.max(0,end-performance.now()))));
}
log({event:'stop',posted,failures,elapsedSeconds:(performance.now()-start)/1000});
process.exitCode=failures?1:0;
