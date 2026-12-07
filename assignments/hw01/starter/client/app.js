const $=id=>document.getElementById(id);
let token=localStorage.getItem('token')??'',last=0,socket;
async function api(path,method='GET',body){
 const r=await fetch('/api'+path,{method,headers:{'Content-Type':'application/json',Authorization:'Bearer '+token},body:body===undefined?undefined:JSON.stringify(body)});
 const data=await r.json();if(!r.ok)throw Error(`${r.status}: ${data.error}`);return data;
}
function show(message){const li=document.createElement('li');li.textContent=`#${message.id} user ${message.userId}: ${message.text}`;$('messages').append(li);last=Math.max(last,message.id);}
function connect(){socket?.disconnect();socket=io({auth:{token}});socket.on('message',show);}
async function channels(){const list=await api('/channels');$('channels').replaceChildren(...list.map(c=>{const o=document.createElement('option');o.value=c.id;o.textContent=c.name;return o;}));}
const channel=()=>'/channels/'+$('channels').value;
function action(id,fn){$(id).onclick=()=>Promise.resolve().then(fn).then(()=>{$('status').textContent='OK';}).catch(e=>{$('status').textContent=e.message;});}
for(const [id,path] of [['signup','/users'],['login','/sessions']])action(id,async()=>{const r=await api(path,'POST',{name:$('name').value,password:$('password').value});token=r.token;localStorage.setItem('token',token);$('identity').textContent=r.user.name;connect();await channels();});
action('logout',()=>{token='';localStorage.removeItem('token');socket?.disconnect();$('identity').textContent='';$('messages').replaceChildren();});
action('create',async()=>{await api('/channels','POST',{name:$('channelName').value});await channels();});
action('refresh',channels);action('join',()=>api(channel()+'/join','POST',{}));
action('open',async()=>{$('messages').replaceChildren();last=0;for(const m of await api(channel()+'/messages'))show(m);});
action('send',async()=>{await api(channel()+'/messages','POST',{text:$('text').value});$('text').value='';});
action('read',()=>api(channel()+'/read','POST',{messageId:last}));
action('unread',async()=>{const r=await api(channel()+'/unread');alert(`Unread: ${r.count}`);});
if(token){connect();api('/me').then(u=>{$('identity').textContent=u.name;return channels();}).catch(e=>{$('status').textContent=e.message;});}
