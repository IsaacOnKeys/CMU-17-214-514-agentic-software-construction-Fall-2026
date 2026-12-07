// Reconstructed fixed load. Preserve hash at release; no third-party packages.
import {writeFile} from 'node:fs/promises';
import {randomUUID} from 'node:crypto';
const args=process.argv.slice(2);
const option=(name,fallback)=>{const i=args.indexOf(name);return i<0?fallback:args[i+1];};
const base=(process.env.BASE_URL??'http://127.0.0.1:3001').replace(/\/$/,'');
const replicas=Number(option('--replicas','1'));
const seconds=Number(option('--seconds','30')),warmup=Number(option('--warmup','10'));
if(![1,2,4].includes(replicas)||seconds<=0||warmup<0)throw Error('Use replicas 1, 2 or 4 and valid positive durations');
const output=option('--output',`scaling-${replicas}.json`),run=randomUUID().replaceAll('-','');
let token;
async function call(path,method='GET',body){
 const r=await fetch(base+path,{method,headers:{'Content-Type':'application/json',...(token?{Authorization:'Bearer '+token}:{})},body:body===undefined?undefined:JSON.stringify(body),signal:AbortSignal.timeout(5000)});
 const value=await r.json();return {ok:r.ok,status:r.status,value,upstream:r.headers.get('x-upstream')};
}
const user=await call('/api/users','POST',{name:'l_'+run,password:'password1'});
if(!user.ok)throw Error('Load setup failed: user');token=user.value.token;
const channel=await call('/api/channels','POST',{name:'l_'+run});if(!channel.ok)throw Error('Load setup failed: channel');
const path='/api/channels/'+encodeURIComponent(channel.value.id)+'/messages';
const text='x'.repeat(256);
for(let i=0;i<100;i++){if(!(await call(path,'POST',{text})).ok)throw Error('Seed failed');}
async function phase(duration){
 const begin=performance.now(),until=begin+duration*1000;
 let completed=0,errors=0,missingUpstream=0;const upstreams={};const latencies=[];
 await Promise.all(Array.from({length:32},(_,worker)=>(async()=>{
  let n=worker;
  while(performance.now()<until){const started=performance.now();
   try{const read=n++%2===1;const r=await call(read?path+'?after=0&limit=50':path,read?'GET':'POST',read?undefined:{text});
    if(r.ok)completed++;else errors++;
    if(r.upstream)upstreams[r.upstream]=(upstreams[r.upstream]??0)+1;else missingUpstream++;
   }catch{errors++;}
   latencies.push(performance.now()-started);
  }
 })()));
 const elapsed=(performance.now()-begin)/1000;latencies.sort((a,b)=>a-b);
 return {elapsed,completed,errors,errorRate:errors/Math.max(1,completed+errors),requestsPerSecond:completed/elapsed,p95Ms:latencies[Math.floor(latencies.length*.95)]??0,upstreams,missingUpstream};
}
await phase(warmup);
const measured=await phase(seconds);
const result={schema:1,replicas,configuration:{workers:32,seconds,warmup,initialMessages:100,textBytes:256,readFraction:.5},acceptanceEligible:seconds===30&&warmup===10,...measured};
result.distributionPass=Object.keys(measured.upstreams).length===replicas&&measured.missingUpstream===0;
await writeFile(output,JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result));
process.exitCode=measured.errorRate<=.01&&result.distributionPass?0:1;
