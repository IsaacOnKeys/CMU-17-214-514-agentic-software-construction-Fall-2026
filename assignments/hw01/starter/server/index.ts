import express from 'express';
import { createServer } from 'node:http';
import { DatabaseSync } from 'node:sqlite';
import { randomUUID, scryptSync, timingSafeEqual } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { Server } from 'socket.io';
import type { Message } from '../shared/types.js';

const db = new DatabaseSync(fileURLToPath(new URL('./data.sqlite', import.meta.url)));
db.exec(`CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT UNIQUE, salt TEXT, hash TEXT);
CREATE TABLE IF NOT EXISTS channels(id INTEGER PRIMARY KEY, name TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS members(user_id INTEGER, channel_id INTEGER, UNIQUE(user_id,channel_id));
CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY, channel_id INTEGER, user_id INTEGER, text TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS reads(user_id INTEGER, channel_id INTEGER, last_id INTEGER, UNIQUE(user_id,channel_id));`);
const sessions = new Map<string, number>();
const app = express();
const http = createServer(app);
const io = new Server(http);
app.use(express.json({limit: '32kb'}));
app.use(express.static(fileURLToPath(new URL('../client', import.meta.url))));
app.get('/api/health', (_req, res) => res.json({ok:true}));
app.post('/api/users', (req, res) => {
  const {name, password} = req.body ?? {};
  if (typeof name !== 'string' || !/^[a-zA-Z0-9_-]{1,40}$/.test(name) || typeof password !== 'string' || password.length < 8) {
    res.status(400).json({error:'invalid_input'}); return;
  }
  const salt = randomUUID();
  try {
    const r = db.prepare('INSERT INTO users(name,salt,hash) VALUES(?,?,?)').run(name,salt,scryptSync(password,salt,32).toString('hex'));
    const token = randomUUID(); sessions.set(token, Number(r.lastInsertRowid));
    res.status(201).json({user:{id:Number(r.lastInsertRowid),name}, token});
  } catch { res.status(409).json({error:'name_taken'}); }
});
app.post('/api/sessions', (req,res) => {
  const {name,password} = req.body ?? {};
  if (typeof name !== 'string' || typeof password !== 'string') { res.status(400).json({error:'invalid_input'}); return; }
  const u = db.prepare('SELECT * FROM users WHERE name=?').get(name) as {id:number;name:string;salt:string;hash:string}|undefined;
  if (!u || !timingSafeEqual(scryptSync(password,u.salt,32),Buffer.from(u.hash,'hex'))) {res.status(401).json({error:'invalid_credentials'}); return;}
  const token=randomUUID(); sessions.set(token,u.id); res.json({user:{id:u.id,name:u.name},token});
});
app.use('/api', (req,res,next) => {
  const id = sessions.get((req.headers.authorization ?? '').replace(/^Bearer /,''));
  if (!id) {res.status(401).json({error:'unauthorized'}); return;}
  res.locals.userId=id; next();
});
app.get('/api/me', (_req,res) => res.json(db.prepare('SELECT id,name FROM users WHERE id=?').get(res.locals.userId)));
app.get('/api/channels', (_req,res) => res.json(db.prepare('SELECT * FROM channels ORDER BY id').all()));
app.post('/api/channels', (req,res) => {
  const name=req.body?.name;
  if(typeof name!=='string' || !/^[a-zA-Z0-9_-]{1,40}$/.test(name)) {res.status(400).json({error:'invalid_input'});return;}
  try {
    const r=db.prepare('INSERT INTO channels(name) VALUES(?)').run(name); const id=Number(r.lastInsertRowid);
    db.prepare('INSERT INTO members VALUES(?,?)').run(res.locals.userId,id);
    res.status(201).json({id,name});
  } catch {res.status(409).json({error:'name_taken'});}
});
app.use('/api/channels/:channelId', (req,res,next) => {
  const id=Number(req.params.channelId);
  if(!Number.isSafeInteger(id)||id<1){res.status(400).json({error:'invalid_input'});return;}
  if(!db.prepare('SELECT id FROM channels WHERE id=?').get(id)){res.status(404).json({error:'not_found'});return;}
  res.locals.channelId=id;next();
});
app.post('/api/channels/:channelId/join', (_req,res) => {
  db.prepare('INSERT OR IGNORE INTO members VALUES(?,?)').run(res.locals.userId,res.locals.channelId);res.json({ok:true});
});
app.get('/api/channels/:channelId/messages', (_req,res) => {
  const messages=db.prepare('SELECT id,channel_id AS channelId,user_id AS userId,text,created_at AS createdAt FROM messages WHERE channel_id=? ORDER BY id DESC LIMIT 50').all(res.locals.channelId);
  res.json(messages);
});
app.post('/api/channels/:channelId/messages', (req,res) => {
  const text=req.body?.text;
  if(typeof text!=='string'||text.trim().length===0||text.length>2000){res.status(400).json({error:'invalid_input'});return;}
  const createdAt=new Date().toISOString();
  const r=db.prepare('INSERT INTO messages(channel_id,user_id,text,created_at) VALUES(?,?,?,?)').run(res.locals.channelId,res.locals.userId,text,createdAt);
  const message:Message={id:Number(r.lastInsertRowid),channelId:res.locals.channelId,userId:res.locals.userId,text,createdAt};
  io.emit('message',message);res.status(201).json(message);
});
app.post('/api/channels/:channelId/read', (req,res) => {
  const id=req.body?.messageId;
  if(!Number.isSafeInteger(id)||id<0){res.status(400).json({error:'invalid_input'});return;}
  db.prepare('INSERT INTO reads VALUES(?,?,?) ON CONFLICT(user_id,channel_id) DO UPDATE SET last_id=excluded.last_id').run(res.locals.userId,res.locals.channelId,id);
  res.json({ok:true});
});
app.get('/api/channels/:channelId/unread', (_req,res) => {
  const row=db.prepare('SELECT last_id FROM reads WHERE channel_id=? ORDER BY rowid DESC LIMIT 1').get(res.locals.channelId) as {last_id:number}|undefined;
  const result=db.prepare('SELECT COUNT(*) AS count FROM messages WHERE channel_id=? AND id>?').get(res.locals.channelId,row?.last_id??0);
  res.json(result);
});
io.on('connection', socket => {
  const userId=sessions.get(String(socket.handshake.auth.token??''));
  if(!userId){socket.disconnect();return;}
  socket.emit('ready',{userId});
});
app.use((_req,res)=>res.status(404).json({error:'not_found'}));
http.listen(Number(process.env.PORT??3001),'127.0.0.1');
