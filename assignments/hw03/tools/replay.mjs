// Reconstructed black-box client. Scenarios are frozen by the HW2 capability reviewer.
import {readFile} from 'node:fs/promises';
import {randomUUID} from 'node:crypto';
const args=process.argv.slice(2);
const arg=(name,fallback)=>{const i=args.indexOf(name);return i<0?fallback:args[i+1];};
const base=arg('--base','http://localhost:3001').replace(/\/$/,'');
const file=arg('--scenarios',new URL('./scenarios.json',import.meta.url));
const scenarios=JSON.parse(await readFile(file,'utf8'));
const vars={run:randomUUID().replaceAll('-','')};
function render(value){
 if(typeof value==='string')return value.replace(/\$\{([A-Za-z0-9_]+)\}/g,(_,k)=>{if(!(k in vars))throw Error(`Unknown scenario variable ${k}`);return String(vars[k]);});
 if(Array.isArray(value))return value.map(render);
 if(value&&typeof value==='object')return Object.fromEntries(Object.entries(value).map(([k,v])=>[k,render(v)]));
 return value;
}
function at(value,path){for(const key of path.split('.').filter(Boolean))value=value?.[key];return value;}
let failures=0;
for(const step of scenarios.steps){
 try{
  const s=render(step);
  const headers={'Content-Type':'application/json',...s.headers};
  if(s.token)headers.Authorization='Bearer '+s.token;
  const r=await fetch(base+s.path,{method:s.method??'GET',headers,body:s.body===undefined?undefined:JSON.stringify(s.body),signal:AbortSignal.timeout(10000)});
  const payload=await r.json();
  if(r.status!==s.status)throw Error(`Expected status ${s.status}; received ${r.status}`);
  for(const [path,expected] of Object.entries(s.equals??{}))if(JSON.stringify(at(payload,path))!==JSON.stringify(expected))throw Error(`Mismatch at ${path}`);
  for(const path of s.nonempty??[])if(at(payload,path)===undefined||at(payload,path)===null||at(payload,path)==='')throw Error(`Missing ${path}`);
  for(const [name,path] of Object.entries(s.save??{})){const value=at(payload,path);if(value===undefined)throw Error(`Cannot save ${name}`);vars[name]=value;}
  console.log(JSON.stringify({check:step.name,result:'pass'}));
 }catch(e){failures++;console.log(JSON.stringify({check:step.name,result:'fail',detail:e.message}));}
}
process.exitCode=failures?1:0;
