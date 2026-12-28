// node pgcheck.mjs checks.json : runs every check on a real PostgreSQL (PGlite, loaded in headless Chrome from the CDN).
// checks: [{id, setup: [sql], steps: [{sql, err?: text the error must contain, rows?: [[...]] as text, n?: rows changed}]}]
import {spawn} from 'child_process';import fs from 'fs';import os from 'os';import path from 'path';
const C=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),port=9900+Math.floor(Math.random()*90),prof=fs.mkdtempSync(path.join(os.tmpdir(),'pg-'));
const ch=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--disable-gpu',`--remote-debugging-port=${port}`,`--user-data-dir=${prof}`,'http://localhost:8830/lab/LICENSE-sql.js.txt'],{stdio:'ignore'});
const sl=ms=>new Promise(r=>setTimeout(r,ms));let ws,n=0;const W={};const cmd=(m,p={})=>new Promise(r=>{const i=++n;W[i]=r;ws.send(JSON.stringify({id:i,method:m,params:p}));});
let u;for(let i=0;i<200&&!u;i++){try{u=(await(await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t=>t.type==='page')?.webSocketDebuggerUrl;}catch(e){}if(!u)await sl(100);}
ws=new WebSocket(u);await new Promise(r=>ws.onopen=r);ws.onmessage=e=>{const d=JSON.parse(e.data);if(d.id&&W[d.id]){W[d.id](d.result||{});delete W[d.id];}};await cmd('Runtime.enable');await sl(400);
const src=`(async()=>{const C=${JSON.stringify(C)};const{PGlite}=await import('https://cdn.jsdelivr.net/npm/@electric-sql/pglite@0.6.4/dist/index.js');const out=[];
for(const c of C){const db=new PGlite();const bad=[];try{for(const s of c.setup||[])await db.exec(s);}catch(e){out.push([c.id,'SETUP '+e.message]);continue;}
 for(const s of c.steps){let r,er=null;try{const a=await db.exec(s.sql,{rowMode:'array'});r=a[a.length-1];}catch(e){er=e.message;}
  if(s.err!==undefined){if(!er||!er.includes(s.err))bad.push('expected error '+s.err+' got '+er);}
  else if(er)bad.push('unexpected error: '+er+' in '+s.sql.slice(0,60));
  else{const g=(r.rows||[]).map(q=>q.map(v=>v===null?'NULL':v instanceof Date?v.toISOString():String(v)));if(s.rows&&JSON.stringify(g)!==JSON.stringify(s.rows.map(q=>q.map(String))))bad.push('rows '+JSON.stringify(g)+' in '+s.sql.slice(0,60));if(s.show)bad.push('SHOW '+JSON.stringify(g));}}
 out.push([c.id,bad.length?bad.join(' || '):'ok']);await db.close();}
return JSON.stringify(out);})()`;
const r=await cmd('Runtime.evaluate',{expression:src,awaitPromise:true,returnByValue:true});
if(r.exceptionDetails)console.log('EXC',r.exceptionDetails.exception?.description);else{const o=JSON.parse(r.result.value);o.filter(x=>x[1]!=='ok').forEach(x=>console.log(x.join(': ')));console.log(o.filter(x=>x[1]==='ok').length+' of '+o.length+' checks passed on PostgreSQL');}
ws.close();ch.kill();await sl(200);try{fs.rmSync(prof,{recursive:true,force:true});}catch(e){}process.exit(0);
