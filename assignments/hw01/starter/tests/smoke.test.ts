import {beforeAll,afterAll,expect,test} from 'vitest';
import {spawn,type ChildProcess} from 'node:child_process';
import {createServer} from 'node:net';
import request from 'supertest';
let child:ChildProcess,base:string;
beforeAll(async()=>{
 const port=await new Promise<number>(resolve=>{const s=createServer();s.listen(0,'127.0.0.1',()=>{const p=(s.address() as {port:number}).port;s.close(()=>resolve(p));});});
 base=`http://127.0.0.1:${port}`;
 child=spawn(process.execPath,['--import','tsx','server/index.ts'],{env:{...process.env,PORT:String(port)},stdio:'pipe'});
 for(let i=0;i<100;i++){try{if((await fetch(base+'/api/health')).ok)return;}catch{}await new Promise(r=>setTimeout(r,50));}
 throw Error('Starter did not become healthy');
},15000);
afterAll(async()=>{if(child?.exitCode===null){child.kill();await new Promise<void>(r=>child.once('exit',()=>r()));}});
test('health endpoint',async()=>{await request(base).get('/api/health').expect(200,{ok:true});});
test('signup and channel happy path',async()=>{
 const user=await request(base).post('/api/users').send({name:'u_'+Date.now(),password:'password1'}).expect(201);
 const c=await request(base).post('/api/channels').set('Authorization','Bearer '+user.body.token).send({name:'c_'+Date.now()}).expect(201);
 expect(c.body.id).toBeGreaterThan(0);
});
