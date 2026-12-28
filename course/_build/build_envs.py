# Live environments that open over a slide (meetings 6, 8 and 9). Run: python3 build_envs.py  ->  ../lab/tx.html, ../lab/site.html, ../lab/desk.html
#   tx.html    meeting 6: the draft of an order. Real SQLite: the tablet's connection, and what everybody else sees.
#   site.html  meeting 8: a booking travels from the diner's phone to the server and to the table. Real SQLite behind it.
#   desk.html  meeting 9: the control desk for messages sorted by a language model. The model's output was prepared in advance, and says so.
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
exec(R('content_bistro.py'))
SQL_D = {k: v.replace('דנה', 'לידיה') for k, v in SQL_D.items()}  # from meeting 6 on the waitress is לידיה
exec(R('data_l8.py'))
exec(R('data_l9.py'))

CSS = r'''
*{box-sizing:border-box}html,body{margin:0;height:100%}body{font-family:Heebo,Rubik,Arial,sans-serif;background:#f6f2ea;color:#16213a;font-size:18px;display:flex;flex-direction:column;overflow:hidden}
button{font:inherit;cursor:pointer}bdi,.en{direction:ltr;unicode-bidi:isolate}
.top{display:flex;gap:10px;align-items:center;padding:9px 16px;background:#fff;border-bottom:1px solid #e4dccd;flex-wrap:wrap}
.top b.t{font-size:20px;margin-left:8px}.ms{display:flex;gap:7px;flex-wrap:wrap}
.ms button{border:2px solid #cdd5ea;background:#fff;border-radius:11px;padding:4px 13px;font-size:16.5px;font-weight:700;color:#2a3858}.ms button.on{background:#1b2d55;border-color:#1b2d55;color:#fff}.ms button.ok::before{content:'✔ ';color:#25a65f}.ms button.on.ok::before{color:#7fe3a8}
.task{margin:10px 16px 0;background:#fff7dd;border-right:7px solid #e8a90c;border-radius:12px;padding:9px 16px;font-size:20px;line-height:1.4}.task.good{background:#dcf5e6;border-color:#25a65f}
.main{flex:1;min-height:0;padding:12px 16px;display:grid;gap:14px}
.card{background:#fff;border-radius:16px;box-shadow:0 2px 0 #e4dccd;padding:12px 14px;min-height:0;overflow:auto}.card h3{margin:0 0 8px;font-size:19px}
.b{border:0;border-radius:12px;padding:9px 14px;font-weight:800;font-size:18px;background:#e3edff;color:#1d4fa8;text-align:right}.b:hover{filter:brightness(.97)}.b:active{transform:translateY(1px)}.b:focus-visible,.ms button:focus-visible{outline:3px solid #ff9d5c;outline-offset:1px}
.b small{display:block;font-family:Menlo,Consolas,monospace;font-weight:500;font-size:13.5px;direction:ltr;text-align:left;opacity:.85;margin-top:2px}
.b.g{background:#25a65f;color:#fff}.b.r{background:#e0454f;color:#fff}.b.k{background:#1b2d55;color:#fff}.b.o{background:#fff;border:2px solid #cdd5ea;color:#2a3858}.b[disabled]{opacity:.45;cursor:default}
.scr{border:9px solid #1b2d55;border-radius:24px;background:#fff;padding:10px 14px;min-height:0;overflow:auto}.scr h3{text-align:center;margin:0 0 8px;font-size:20px}
.li{border-radius:11px;padding:7px 13px;margin-bottom:7px;font-weight:700;font-size:19px;background:#dcf5e6;color:#0d5c30;animation:pop .35s both}.li.d{background:#fff0d2;color:#8a4b00;border:2px dashed #e8960c}.li.n{background:#f1f3f9;color:#5d6a86;border:2px dashed #c9d2e6;text-align:center;font-weight:600}
@keyframes pop{from{opacity:0;transform:translateY(8px) scale(.97)}}
table{border-collapse:collapse;width:100%;font-size:17px}th{background:#1b2d55;color:#fff;padding:5px 9px;text-align:right;position:sticky;top:0;font-weight:700}td{padding:5px 9px;border-bottom:1px solid #ece6da}tr.new td{background:#dcf5e6;animation:pop .5s both}tr.bad td{background:#fde8e6}tr.y td{background:#fff0d2}
.st{display:inline-block;border-radius:20px;padding:4px 16px;font-weight:800;font-size:18px;background:#eef1f8;color:#5d6a86}.st.op{background:#fff0d2;color:#8a4b00;box-shadow:0 0 0 3px rgba(232,150,12,.25)}
.dim{color:#5d6a86;font-size:16px;line-height:1.4}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
'''
SHELL = '''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%(title)s</title>
<link rel="stylesheet" href="../assets/fonts.css"><style>%(css)s</style></head><body>
%(body)s
%(sql)s<script>
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const PM=+(new URLSearchParams(location.search).get('m')||1);
addEventListener('keydown',e=>{if(e.key==='Escape'&&parent!==window)parent.postMessage({envClose:true},'*');});
%(js)s
</script></body></html>
'''


def page(name, title, css, body, js, sql=True):
    out = SHELL % dict(title=title, css=CSS + css, body=body, js=js, sql='<script src="sql-wasm.js"></script>\n' if sql else '')
    for bad in ('—', '־', '–', '…'):
        assert bad not in out, (name, bad, out[out.find(bad) - 50:out.find(bad) + 20])
    open(os.path.join(H, '..', 'lab', name), 'w', encoding='utf8').write(out)
    print(name, len(out))


# ================================================================== tx.html
TX_CSS = '''
.main{grid-template-columns:300px minmax(0,1fr) minmax(0,1fr);grid-template-rows:minmax(0,1.25fr) minmax(0,1fr)}
.cmds{grid-row:1/3;display:flex;flex-direction:column;gap:8px}.cmds h3{margin:0}
.log{grid-column:2/4}.log td:nth-child(1){width:34px;color:#8a96b2}.log td.c{font-family:Menlo,Consolas,monospace;direction:ltr;text-align:left;font-size:15px;width:44%;line-height:1.3}
.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.scr{position:relative}.off{position:absolute;inset:0;background:#0b1020;color:#fff;display:grid;place-items:center;font-size:24px;font-weight:800;border-radius:14px;text-align:center}
'''
TX_BODY = '''<div class="top"><b class="t">📝 הטיוטה של לידיה</b><div class="ms" id="ms"></div><span class="st" id="st" style="margin-right:auto"></span></div>
<div class="task" id="task"></div>
<div class="main">
<div class="card cmds"><h3>הפקודות של הטאבלט</h3>
<button class="b k" data-c="begin">BEGIN: פותחים טיוטה</button>
<button class="b" data-c="order">🧾 הזמנה 1217, שולחן 4<small>INSERT INTO orders ...</small></button>
<div class="two"><button class="b" data-c="pasta">🍝 פסטה × 1</button><button class="b" data-c="salad">🥗 סלט × 1</button></div>
<button class="b" data-c="salad0" style="background:#fde8e6;color:#a3222b">🥗 סלט × 0, כמות שגויה</button>
<div class="two"><button class="b g" data-c="commit">COMMIT</button><button class="b r" data-c="rollback">ROLLBACK</button></div>
<button class="b o" data-c="crash">🔌 הטאבלט נכבה</button>
<button class="b o" data-c="reset">↺ מתחילים מחדש</button></div>
<div class="scr" id="me"><h3>📱 הטאבלט של לידיה</h3><div class="ls"></div></div>
<div class="scr" id="kit"><h3>🍳 מסך המטבח</h3><div class="ls"></div></div>
<div class="card log"><h3>מה קרה, פקודה אחר פקודה</h3><table><thead><tr><th>#</th><th>הפקודה</th><th>מה המסד עשה</th><th>המטבח רואה</th></tr></thead><tbody id="log"></tbody></table></div>
</div>'''
TX_JS = r'''
const BASE=__BASE__,CMD=__CMD__;
const NM={1:'פסטה',2:'סלט',3:'דג'};
const M=[
 {t:'הזמנה שלמה',q:'<b>המשימה:</b> שהמטבח יראה את ההזמנה, הפסטה והסלט <b>בבת אחת,</b> ולא אחת אחת.',ok:s=>s.kit.length===3&&s.jump>=3,g:'הכול הופיע ברגע אחד, ב-COMMIT. עד אז המטבח היה ריק.'},
 {t:'חצי הזמנה',q:'<b>המשימה:</b> לגרום לתקלה. שהמטבח יראה הזמנה עם פסטה, <b>בלי הסלט,</b> אחרי שהסלט נדחה. יש יותר מדרך אחת.',ok:s=>s.kit.length===2&&s.kit.includes('פסטה × 1')&&s.fail,g:s=>s.everTx?'ככה: הסלט נדחה, ובכל זאת נשלח COMMIT. הטיוטה נשמרה כמו שהיא, חצי.':'ככה: בלי BEGIN כל פקודה נשמרה לבד. לא היה מה לבטל.'},
 {t:'להתחרט',q:'<b>המשימה:</b> לפתוח טיוטה, להכניס הזמנה ופסטה, ולגרום להכול להיעלם, <b>בלי שהמטבח ראה אי פעם משהו.</b>',ok:s=>s.last==='rollback'&&s.done&&!s.kit.length&&s.max===0&&s.had>=2,g:'ROLLBACK זרק את כל הטיוטה. מבחינת המטבח, זה לא קרה.'},
 {t:'הטאבלט נכבה',q:'<b>המשימה:</b> לכבות את הטאבלט באמצע הזמנה, כך <b>שהמטבח לא יקבל חצי הזמנה.</b> מה צריך לעשות לפני?',ok:s=>s.last==='crash'&&!s.kit.length&&s.had>=2,g:'הטיוטה לא קיבלה COMMIT, ולכן המסד ביטל אותה לבד.'},
 {t:'חופשי',q:'<b>חופשי:</b> נסו כל סדר שתרצו. שאלה לכיתה לפני כל לחיצה: מה יראה המטבח?',ok:()=>false}];
let SQL,me,kit,snap,tx,S,cur=PM>=1&&PM<=M.length?PM-1:0,k=0,done={};
const see=d=>{const o=d.exec('SELECT table_no FROM orders WHERE order_id = 1217'),i=d.exec('SELECT dish_id, quantity FROM order_items WHERE order_id = 1217 ORDER BY item_id');
 return (o.length?['הזמנה 1217, שולחן '+o[0].values[0][0]]:[]).concat(i.length?i[0].values.map(r=>NM[r[0]]+' × '+r[1]):[]);};
const HE=e=>/CHECK/.test(e)?'נדחתה: הכמות חייבת להיות 1 לפחות':/UNIQUE/.test(e)?'נדחתה: השורה הזאת כבר קיימת':/FOREIGN/.test(e)?'נדחתה: אין עדיין הזמנה 1217':/within a transaction/.test(e)?'נדחתה: כבר יש טיוטה פתוחה':/no transaction/.test(e)?'נדחתה: אין טיוטה פתוחה, ולכן אין מה לסיים':e;
function open(b){const d=new SQL.Database(b);d.run('PRAGMA foreign_keys = ON;');return d;}
function reset(){[me,kit].forEach(d=>{try{d&&d.close()}catch(e){}});me=open();me.exec(BASE);snap=me.export();me.close();me=open(snap);kit=open(snap);tx=false;k=0;
 S={kit:[],jump:0,fail:false,everTx:false,last:'',done:false,max:0,had:0,off:false};$('#log').innerHTML='';draw();}
function run(c){if(c==='reset'){reset();return;}if(S.off){return;}
 let msg,ok=true;const before=S.kit.length;S.last=c;S.done=true;
 if(c==='crash'){me.close();me=open(snap);msg=tx?'החיבור נסגר בלי COMMIT. הטיוטה בוטלה':'החיבור נסגר. מה שנשמר, נשאר';tx=false;S.off=true;}
 else{try{me.exec(CMD[c]);if(c==='begin'){tx=true;S.everTx=true;}if(c==='commit'||c==='rollback')tx=false;
   msg=c==='begin'?'נפתחה טיוטה':c==='commit'?'כל הטיוטה נשמרה, יחד':c==='rollback'?'כל הטיוטה נזרקה, חזרה ל-BEGIN':tx?'נכנסה לטיוטה':'נשמרה מיד: אין טיוטה פתוחה';}
  catch(e){ok=false;S.done=false;if(c==='salad0')S.fail=true;msg=HE(String(e.message||e));if(tx&&c!=='begin')msg+='. שאר הטיוטה לא נפגעה';}
  if(!tx&&ok){snap=me.export();me.run('PRAGMA foreign_keys = ON;');kit.close();kit=open(snap);}}
 S.kit=see(kit);S.had=Math.max(S.had,see(me).length);S.jump=S.kit.length-before;S.max=Math.max(S.max,S.kit.length);k++;
 const tr=document.createElement('tr');tr.className=ok?'':'bad';
 tr.innerHTML='<td>'+k+'</td><td class="c">'+esc((CMD[c]||'power off').replace(/\s*\(.*VALUES/,' ... VALUES').slice(0,64))+'</td><td>'+(ok?'✔ ':'✘ ')+msg+'</td><td>'+(S.kit.length?S.kit.join(', '):'כלום')+'</td>';
 $('#log').prepend(tr);draw();
 const m=M[cur];if(m.ok(S)){done[cur]=1;const t=$('#task');t.className='task good';t.innerHTML='<b>🎉 הצליח.</b> '+(typeof m.g==='function'?m.g(S):m.g)+(cur<M.length-1?' <button class="b k" id="nx" style="padding:3px 14px">למשימה הבאה ←</button>':'');const n=$('#nx');if(n)n.onclick=()=>pick(cur+1);marks();}}
function draw(){const a=S.off?[]:see(me),b=see(kit),L=(r,d,e)=>r.length?r.map(x=>'<div class="li '+(d&&!b.includes(x)?'d':'')+'">'+x+'</div>').join(''):'<div class="li n">'+e+'</div>';
 $('#me .ls').innerHTML=L(a,true,tx?'טיוטה ריקה':'המסך ריק')+(S.off?'<div class="off">🔌 כבוי<br><button class="b o" id="on">להדליק מחדש</button></div>':'');$('#kit .ls').innerHTML=L(b,false,'המסך ריק');
 const o=$('#on');if(o)o.onclick=()=>{S.off=false;draw();};
 const s=$('#st');s.className='st'+(tx?' op':'');s.textContent=tx?'✏️ טיוטה פתוחה':'אין טיוטה: כל פקודה נשמרת מיד';}
function marks(){$('#ms').innerHTML=M.map((m,i)=>'<button data-i="'+i+'" class="'+(i===cur?'on ':'')+(done[i]?'ok':'')+'">'+(i+1)+'. '+m.t+'</button>').join('');}
function pick(i){cur=i;$('#task').className='task';$('#task').innerHTML=M[i].q;marks();reset();}
$('#ms').onclick=e=>{const b=e.target.closest('button');if(b)pick(+b.dataset.i);};
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>run(b.dataset.c));
initSqlJs({locateFile:f=>f}).then(q=>{SQL=q;pick(cur);window.__env={run,pick,S:()=>S,done};});
'''
_IO = "INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at) VALUES (1217, 4, 26, 3, '2026-11-27 21:15')"
_II = lambda i, d, q, p: f"INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid) VALUES ({i}, 1217, {d}, {q}, {p})"
_CM = {'begin': 'BEGIN', 'order': _IO, 'pasta': _II(30, 1, 1, 62), 'salad0': _II(31, 2, 0, 44), 'salad': _II(31, 2, 1, 44), 'commit': 'COMMIT', 'rollback': 'ROLLBACK'}
page('tx.html', 'הטיוטה של לידיה: BEGIN, COMMIT ו-ROLLBACK', TX_CSS, TX_BODY,
     TX_JS.replace('__BASE__', json.dumps(WEEK(), ensure_ascii=False)).replace('__CMD__', json.dumps(_CM, ensure_ascii=False)))


# ================================================================== site.html
SITE_CSS = '''
.main{grid-template-columns:330px minmax(0,1.15fr) minmax(0,1fr)}
.left{display:flex;flex-direction:column;gap:12px;min-height:0}.ph{border:10px solid #16213a;border-radius:30px;background:#fff;padding:12px 14px;flex:1;min-height:0;overflow:auto}.ph h3{margin:0 0 8px;text-align:center;font-size:19px}
.f{display:grid;grid-template-columns:82px 1fr;gap:6px 8px;align-items:center;font-size:17px;font-weight:700}.f input,.f select{font:inherit;border:2px solid #cdd5ea;border-radius:9px;padding:4px 9px;width:100%;background:#fbfcff}
.ph .b{width:100%;text-align:center;margin-top:9px}.ans{margin-top:9px;border-radius:12px;padding:8px 12px;font-weight:800;font-size:17.5px;line-height:1.35;background:#f1f3f9;color:#5d6a86}.ans.g{background:#dcf5e6;color:#0d5c30}.ans.r{background:#fde8e6;color:#a3222b}
.sw{display:flex;align-items:center;gap:10px;background:#fff;border-radius:14px;padding:9px 13px;box-shadow:0 2px 0 #e4dccd;font-weight:800;font-size:17px;cursor:pointer}.sw input{width:22px;height:22px;accent-color:#25a65f}.sw small{display:block;font-weight:500;color:#5d6a86;font-size:15px}
.e{border-radius:12px;padding:7px 12px;margin-bottom:8px;background:#f1f3f9;animation:pop .35s both;border-right:7px solid #8a96b2;font-size:17px;line-height:1.35}.e.rq{background:#e3edff;border-color:#2f6fd6}.e.db{background:#efeaff;border-color:#6d4df2}.e.g{background:#dcf5e6;border-color:#25a65f}.e.r{background:#fde8e6;border-color:#e0454f}.e b.w{display:inline-block;min-width:62px}
.e code{display:block;direction:ltr;text-align:left;font-family:Menlo,Consolas,monospace;font-size:14.5px;margin-top:4px;white-space:pre-wrap;color:#24324f}.e .cd{font-family:Rubik,Heebo;font-weight:900;font-size:19px}
.db2 h3{margin-top:4px}.db2 table{font-size:15.5px}.db2 td,.db2 th{padding:4px 7px;white-space:nowrap}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:8px}.pair .ph{padding:9px 9px;border-width:8px;border-radius:22px}.pair .f{grid-template-columns:1fr}.pair .f label{display:none}
'''
SITE_BODY = '''<div class="top"><b class="t">🔎 מהלחיצה לשורה</b><div class="ms" id="ms"></div><button class="b o" id="rs" style="margin-right:auto;padding:4px 13px;font-size:16.5px">↺ מתחילים מחדש</button></div>
<div class="task" id="task"></div>
<div class="main"><div class="left"><div id="ph" style="display:contents"></div><div id="sw"></div></div>
<div class="card" id="srvc"><h3>🖥️ השרת: מה הוא מקבל, ומה הוא עושה</h3><div id="srv"></div></div>
<div class="card db2"><h3>🛢️ המסד בענן <span class="dim" id="cnt"></span></h3><div id="db"></div></div></div>'''
SITE_JS = r'''
const BASE=__BASE__,LOCK=__LOCK__;const D='2027-01-21';
const M=[
 {t:'לעקוב אחרי לחיצה',q:'<b>המשימה:</b> לשלוח הזמנה אחת, ולעקוב אחריה: מהטלפון לשרת, מהשרת למסד, ובחזרה. באיזה רגע הסועד יודע?',sw:null,ok:s=>s.codes.includes(201),g:'רק אחרי COMMIT השרת ענה 201, ורק אז הטלפון הראה ״נשמר״.'},
 {t:'נתונים שגויים',q:'<b>המשימה:</b> לשלוח הזמנה ל-0 אנשים, פעם בלי בדיקה בשרת ופעם עם. בשני המקרים היא תידחה. <b>מה ההבדל עבור הסועד?</b>',sw:'chk',size:0,ok:s=>s.codes.includes(500)&&s.codes.includes(400),g:'המסד עצר בשני המקרים, אבל רק כשהשרת בודק הסועד מבין מה לתקן.'},
 {t:'השולחן האחרון',q:'<b>המשימה:</b> נשאר שולחן אחד ב-19:00. שני סועדים לוחצים יחד. קודם בלי הכלל במסד, ואחר כך איתו.',sw:'lock',two:1,ok:s=>s.dbl&&s.codes.includes(409),g:'שני השרתים בדקו, ושניהם ראו שולחן פנוי. רק הכלל במסד הכריע.'},
 {t:'לחיצה כפולה',q:'<b>המשימה:</b> הסועד לא בטוח שזה נשלח, ולוחץ שוב. קודם בלי מספר בקשה, ואחר כך איתו. כמה שולחנות נתפסים?',sw:'rid',slot:'21:00',twice:1,ok:s=>s.twodup&&s.same,g:'אותו מספר בקשה פעמיים, הזמנה אחת. השרת זיהה את השנייה, והחזיר את אותה תשובה.'},
 {t:'אורח סקרן',q:'<b>המשימה:</b> מישהו באינטרנט לא מזמין שולחן. הוא מבקש את <b>כל הרשימה,</b> עם המפתח שכתוב בדף האתר. קודם בלי הרשאות, ואחר כך איתן.',sw:'rls',spy:1,ok:s=>s.leak&&s.safe,g:'אותו מפתח, אותה בקשה. ההבדל היחיד הוא כלל ההרשאות במסד.'}];
const SW={chk:['🛡️ השרת בודק את הנתונים','לפני שהוא פונה למסד'],lock:['🔒 כלל במסד: שולחן אחד, הזמנה אחת','UNIQUE על שולחן, תאריך ושעה'],rid:['🔁 לכל הזמנה מספר בקשה','לחיצה חוזרת שולחת אותו מספר'],rls:['👁 הרשאות לפי שורה','אורח רואה רק את מה שלו']};
let SQL,db,cur=PM>=1&&PM<=M.length?PM-1:0,on={},S,done={},busy=false,rid=700,FAST=/fast/.test(location.search);
const wait=ms=>new Promise(r=>setTimeout(r,FAST?0:ms));
const q=x=>{const r=db.exec(x);return r.length?r[0].values:[]};
const lg=(c,h,code)=>{const e=document.createElement('div');e.className='e '+c;e.innerHTML=h+(code?'<code>'+esc(code)+'</code>':'');$('#srv').appendChild(e);$('#srvc').scrollTop=1e6;};
const CODE={200:'כבר שמור',201:'נוצר',400:'הבקשה לא תקינה',409:'התנגשות',500:'שגיאה לא צפויה בשרת'};
function reset(keep){if(db)db.close();db=new SQL.Database();db.run('PRAGMA foreign_keys = ON;');db.exec(BASE);if(on.lock)db.exec(LOCK);if(!keep)S={codes:[]};$('#srv').innerHTML='<p class="dim">השרת מחכה לבקשה. לחצו על הכפתור בטלפון.</p>';draw();phones();}
function draw(nw){const r=q('SELECT r.reservation_id, r.table_no, g.guest_name, r.phone, r.slot, r.party_size FROM reservations r JOIN guests g ON g.phone = r.phone ORDER BY r.reservation_id');
 const seen={};r.forEach(x=>{const y=x[1]+x[4];seen[y]=(seen[y]||0)+1;});
 $('#cnt').textContent='('+r.length+' הזמנות)';
 $('#db').innerHTML='<div class="dim" style="margin-bottom:4px">reservations, יום חמישי 21.1.2027</div><table><tr><th>#</th><th>שולחן</th><th>שם</th><th>טלפון</th><th>שעה</th><th>אנשים</th></tr>'+r.map(x=>'<tr class="'+(seen[x[1]+x[4]]>1?'bad':x[0]>3?'new':'')+'">'+x.map((v,i)=>'<td>'+(i===3||i===4?'<bdi>'+v+'</bdi>':v)+'</td>').join('')+'</tr>').join('')+'</table>'
  +(r.some(x=>seen[x[1]+x[4]]>1)?'<div class="e r" style="margin-top:9px"><b>שתי משפחות, שולחן אחד, אותה שעה.</b></div>':'')
  +'<div class="dim" style="margin:12px 0 4px">dining_tables</div><table><tr><th>שולחן</th><th>מקומות</th></tr>'+q('SELECT table_no, seats FROM dining_tables').map(x=>'<tr><td>'+x[0]+'</td><td>'+x[1]+'</td></tr>').join('')+'</table>';}
const PH=(i,n,p,z,sl,b)=>'<div class="ph" data-p="'+i+'"><h3>📱 '+(M[cur].two?(i?'סועדת ב':'סועד א'):'הטלפון של הסועד')+'</h3><div class="f"><label>שם</label><input class="fn" value="'+n+'"><label>טלפון</label><input class="fp" dir="ltr" value="'+p+'"><label>שעה</label><select class="fs"><option'+(sl==='19:00'?' selected':'')+'>19:00</option><option'+(sl==='21:00'?' selected':'')+'>21:00</option></select><label>אנשים</label><input class="fz" type="number" value="'+z+'"></div>'+(b?'<button class="b g go">'+b+'</button>':'')+'<div class="ans">עוד לא נשלח</div></div>';
function phones(){const m=M[cur],h=$('#ph');
 if(m.spy)h.innerHTML='<div class="ph" data-p="0"><h3>🕵️ דפדפן של זר</h3><p class="dim" style="font-size:17px">הוא פתח את קוד הדף, ומצא בו את המפתח הציבורי. עכשיו הוא שולח:</p><div class="e rq"><code>GET /reservations</code></div><button class="b r go">תראו לי את כל ההזמנות</button><div class="ans">עוד לא נשלח</div></div>';
 else if(m.two)h.innerHTML='<div class="pair" style="flex:1;min-height:0">'+PH(0,'נעמה','050-0000201',7,'19:00','')+PH(1,'גיל','052-0000202',6,'19:00','')+'</div><button class="b g go" style="text-align:center">⚡ שניהם לוחצים באותה שנייה</button>';
 else h.innerHTML=PH(0,m.twice?'תמר':'נעמה',m.twice?'050-0000101':'050-0000201',m.size===undefined?(m.twice?3:7):m.size,m.slot||'19:00',m.twice?'שמרו לי שולחן (לוחץ פעמיים)':'שמרו לי שולחן');
 const k=m.sw;$('#sw').innerHTML=k?'<label class="sw"><input type="checkbox" id="tg" '+(on[k]?'checked':'')+'><span>'+SW[k][0]+'<small>'+SW[k][1]+'</small></span></label>':'';
 const t=$('#tg');if(t)t.onchange=()=>{on[k]=t.checked;reset(true);};
 h.querySelectorAll('.go').forEach(b=>b.onclick=()=>go(b));}
const rd=i=>{const p=$('.ph[data-p="'+i+'"]');return{i,name:$('.fn',p).value.trim(),phone:$('.fp',p).value.trim(),slot:$('.fs',p).value,n:$('.fz',p).value};};
const ans=(i,c,t)=>{const a=$('.ph[data-p="'+i+'"] .ans');a.className='ans '+c;a.innerHTML=t;};
const freeQ=r=>"SELECT table_no FROM dining_tables\nWHERE seats >= "+(parseInt(r.n)||0)+"\n  AND table_no NOT IN (SELECT table_no FROM reservations\n    WHERE res_date = '"+D+"' AND slot = '"+r.slot+"' AND status = 'פעילה')\nORDER BY seats LIMIT 1";
const reply=(r,c,t)=>{S.codes.push(c);lg(c<300?'g':'r','<b class="w">תשובה</b> <span class="cd"><bdi>'+c+'</bdi></span> '+CODE[c]+(M[cur].two?' ('+esc(r.name)+')':''));ans(r.i,c<300?'g':'r',t);};
const who=r=>M[cur].two?' ('+esc(r.name)+')':'';
async function look(r){lg('rq','<b class="w">בקשה</b>'+who(r)+' מהאתר',"POST /reservations\n"+JSON.stringify({name:r.name,phone:r.phone,slot:r.slot,party_size:+r.n})+(r.rid?'\nrequest_id: '+r.rid:''));ans(r.i,'','נשלח, מחכים לתשובה');await wait(700);
 if(on.chk&&(!(+r.n>=1&&+r.n<=8)||!r.name||!r.phone)){lg('','<b class="w">בדיקה</b> השרת בודק: שם, טלפון, 1 עד 8 אנשים. ✘');await wait(500);reply(r,400,'כמה אתם? אפשר להזמין ל-1 עד 8 אנשים.');return null;}
 if(on.chk){lg('','<b class="w">בדיקה</b> השרת בודק: שם, טלפון, 1 עד 8 אנשים. ✔');await wait(400);}
 if(r.rid){const o=q("SELECT table_no FROM reservations WHERE request_id = '"+r.rid+"'");if(o.length){lg('db','<b class="w">מסד</b> מספר הבקשה כבר קיים: שולחן '+o[0][0],"SELECT table_no FROM reservations\nWHERE request_id = '"+r.rid+"'");await wait(500);S.same=true;reply(r,200,'✔ נשמר לכם שולחן '+o[0][0]);return null;}}
 const f=q(freeQ(r));lg('db','<b class="w">מסד</b>'+who(r)+' יש שולחן פנוי? '+(f.length?'<b>שולחן '+f[0][0]+'</b>':'<b>אין</b>'),freeQ(r));await wait(700);
 if(!f.length){reply(r,409,'אין שולחן פנוי בשעה הזאת.');return null;}return f[0][0];}
async function write(r,t){const Q=x=>String(x).replace(/'/g,"''"),z=String(r.n).trim()===''?'NULL':(+r.n);
 const a="INSERT INTO guests VALUES ('"+Q(r.phone)+"', '"+Q(r.name)+"')\n  ON CONFLICT (phone) DO NOTHING",b="INSERT INTO reservations (table_no, phone, res_date, slot, party_size, request_id)\nVALUES ("+t+", '"+Q(r.phone)+"', '"+D+"', '"+r.slot+"', "+z+", "+(r.rid?"'"+r.rid+"'":'NULL')+")";
 try{db.exec('BEGIN');db.exec(a);db.exec(b);db.exec('COMMIT');lg('db','<b class="w">מסד</b>'+who(r)+' הסועד וההזמנה נשמרו, יחד','BEGIN;\n'+a+';\n'+b+';\nCOMMIT;');draw();await wait(600);reply(r,201,'✔ נשמר לכם שולחן '+t+', בשעה <bdi>'+r.slot+'</bdi>');return true;}
 catch(e){try{db.exec('ROLLBACK');}catch(_){}
  const m=String(e.message||e),u=/UNIQUE/.test(m);lg('db','<b class="w">מסד</b>'+who(r)+' ✘ סירב. <b>ROLLBACK</b>: גם הסועד לא נשמר','BEGIN; ... ROLLBACK;\nError: '+m);await wait(600);
  if(u)reply(r,409,'השולחן נתפס ממש עכשיו. רוצים <bdi>21:00</bdi>?');else reply(r,500,'משהו השתבש. נסו שוב מאוחר יותר.');return false;}}
async function go(btn){if(busy)return;busy=true;btn.disabled=true;const m=M[cur];const p=$('#srv p');if(p)p.remove();
 if(m.spy){lg('rq','<b class="w">בקשה</b> עם המפתח הציבורי','GET /reservations');await wait(700);const r=q('SELECT g.guest_name, r.phone, r.slot FROM reservations r JOIN guests g ON g.phone = r.phone');
  if(on.rls){lg('db','<b class="w">מסד</b> כלל ההרשאות: אורח לא מזוהה רואה <b>0 שורות</b>');await wait(500);lg('g','<b class="w">תשובה</b> <span class="cd"><bdi>200</bdi></span> רשימה ריקה','[]');ans(0,'g','רשימה ריקה. אין מה לראות.');S.safe=true;}
  else{lg('db','<b class="w">מסד</b> אין כלל הרשאות: מחזיר את כל הטבלה');await wait(500);lg('r','<b class="w">תשובה</b> <span class="cd"><bdi>200</bdi></span> '+r.length+' סועדים, עם טלפון',r.map(x=>JSON.stringify({name:x[0],phone:x[1],slot:x[2]})).join('\n'));ans(0,'r','קיבל '+r.length+' שמות וטלפונים.');S.leak=true;}}
 else if(m.two){const a=rd(0),b=rd(1);const ta=await look(a),tb=await look(b);if(ta)await write(a,ta);if(tb)await write(b,tb);
  if(q("SELECT 1 FROM reservations WHERE status = 'פעילה' GROUP BY table_no, slot HAVING COUNT(*) > 1").length)S.dbl=true;}
 else{const n=m.twice?2:1,id=on.rid?'R-'+(++rid):'';for(let i=0;i<n;i++){const r=rd(0);if(id)r.rid=id;if(i)lg('','<b>הסועד לחץ שוב.</b>');const t=await look(r);if(t)await write(r,t);await wait(300);}
  if(m.twice&&!on.rid&&q('SELECT COUNT(*) FROM reservations')[0][0]>=5)S.twodup=true;}
 busy=false;btn.disabled=false;
 if(m.ok(S)&&!done[cur]){done[cur]=1;const t=$('#task');t.className='task good';t.innerHTML='<b>🎉 ראינו את זה.</b> '+m.g+(cur<M.length-1?' <button class="b k" id="nx" style="padding:3px 14px">למשימה הבאה ←</button>':'');const n=$('#nx');if(n)n.onclick=()=>pick(cur+1);marks();}
 else if(m.sw&&!done[cur]&&!on[m.sw]){$('#sw .sw').style.boxShadow='0 0 0 4px #ff9d5c';}}
function marks(){$('#ms').innerHTML=M.map((m,i)=>'<button data-i="'+i+'" class="'+(i===cur?'on ':'')+(done[i]?'ok':'')+'">'+(i+1)+'. '+m.t+'</button>').join('');}
function pick(i){if(busy)return;cur=i;on={};$('#task').className='task';$('#task').innerHTML=M[i].q;marks();reset();}
$('#ms').onclick=e=>{const b=e.target.closest('button');if(b)pick(+b.dataset.i);};$('#rs').onclick=()=>{if(!busy){done[cur]=0;const o=on;pick(cur);on=o;reset();}};
initSqlJs({locateFile:f=>f}).then(x=>{SQL=x;pick(cur);window.__env={pick,go,S:()=>S,on,done,q,setOn:(k,v)=>{const t=$('#tg');t.checked=v;t.onchange();}};});
'''
_site = SETUP('dining_tables') + '\n' + RES_ALL
page('site.html', 'מהלחיצה לשורה: האתר, השרת והמסד', SITE_CSS, SITE_BODY,
     SITE_JS.replace('__BASE__', json.dumps(_site, ensure_ascii=False)).replace('__LOCK__', json.dumps(LOCK, ensure_ascii=False)))


# ---------------------------------------------------------------- meeting 8, the files of the homework (Postgres)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lab')
RAW7 = [('1', '4', '052-0000102', '2027-02-04', '19:00', '4'), ('2', '2', '050-0000101', '2027-02-04', '19:00', '2'), ('3', 'ליד החלון', '054-0000103', '2027-02-04', '19:00', '5'), ('4', '6', '054-0000103', '2027-02-04', '21:00', '6'),
        ('5', '9', '052-0000102', '2027-02-05', '19:00', '12'), ('6', '4', '', '2027-02-05', '21:00', '3'), ('7', '9', '050-0000101', '2027-02-05', '21:00', '7'), ('8', '2', '054-0000103', '2027-02-06', '19:00', '2')]
open(os.path.join(OUT, 'bookings.csv'), 'w', encoding='utf-8-sig', newline='').write('line,table_no,phone,res_date,slot,party_size\n' + ''.join(','.join(r) + '\n' for r in RAW7))
_pk = 'reservation_id INTEGER PRIMARY KEY'
assert RES_T.count(_pk) == 1
_pg = RES_T.replace(_pk, 'reservation_id INTEGER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY')
_res = RES_D.replace('(reservation_id, table_no', '(table_no').replace("(1, 2, '", "(2, '").replace("(2, 4, '", "(4, '").replace("(3, 6, '", "(6, '")
open(os.path.join(OUT, 'bistro-reservations.sql'), 'w', encoding='utf8').write(f"""-- הביסטרו: הזמנות מקום. כל הנתונים בדויים.
-- מריצים ב-SQL Editor של Supabase, בפרויקט לניסוי בלבד. סדר הפקודות חשוב.

CREATE TABLE dining_tables (
  table_no INTEGER PRIMARY KEY,
  seats INTEGER NOT NULL
);
INSERT INTO dining_tables VALUES (2, 2), (4, 4), (6, 6), (9, 8);

{GUESTS_T}
{GUESTS_D}

-- ב-Postgres המסד ממספר את ההזמנות לבד בזכות GENERATED BY DEFAULT AS IDENTITY.
{_pg}
{_res}

-- שולחן אחד, תאריך אחד, שעה אחת: הזמנה פעילה אחת.
{LOCK}

-- הרשאות: בלי כלל נוסף, מי שמגיע דרך האתר לא רואה כלום. אתם, במסך הניהול, רואים הכול.
ALTER TABLE dining_tables ENABLE ROW LEVEL SECURITY;
ALTER TABLE guests ENABLE ROW LEVEL SECURITY;
ALTER TABLE reservations ENABLE ROW LEVEL SECURITY;

-- טבלת קליטה לקובץ bookings.csv. אחרי היצירה: Table Editor, הטבלה raw_bookings, Insert, Import data from CSV.
CREATE TABLE raw_bookings (
  line INTEGER, table_no TEXT, phone TEXT,
  res_date TEXT, slot TEXT, party_size INTEGER
);
ALTER TABLE raw_bookings ENABLE ROW LEVEL SECURITY;

-- משימה 1: ארבעה ניסיונות לשבור. מריצים אחד אחד, בלי שני המקפים שבתחילת השורה.
-- INSERT INTO reservations (table_no, phone, res_date, slot, party_size) VALUES (4, '050-0000101', '2027-01-28', '19:00', 0);
-- INSERT INTO reservations (table_no, phone, res_date, slot, party_size) VALUES (5, '050-0000101', '2027-01-28', '19:00', 3);
-- INSERT INTO reservations (table_no, phone, res_date, slot, party_size) VALUES (4, '050-0000101', '2027-01-28', '20:30', 3);
-- INSERT INTO reservations (table_no, phone, res_date, slot, party_size) VALUES (4, '050-0000101', '2027-01-28', '19:00', 3);

-- משימה 2: מעבירים מטבלת הקליטה רק שורות תקינות. ::INTEGER ו-::DATE הופכים טקסט למספר ולתאריך.
-- INSERT INTO reservations (table_no, phone, res_date, slot, party_size)
-- SELECT table_no::INTEGER, phone, res_date::DATE, slot, party_size
-- FROM raw_bookings
-- WHERE table_no IN (SELECT table_no::TEXT FROM dining_tables)
--   AND COALESCE(phone, '') <> ''
--   AND party_size BETWEEN 1 AND 8;

-- משימה 3: השורות שלא עברו. הרשימה הזאת הולכת ללידיה.
-- SELECT line, table_no, phone, party_size
-- FROM raw_bookings
-- WHERE table_no NOT IN (SELECT table_no::TEXT FROM dining_tables)
--   OR COALESCE(phone, '') = ''
--   OR party_size NOT BETWEEN 1 AND 8;
""")


# ================================================================== desk.html (meeting 9)
DESK_CSS = '''
.main{display:block;min-height:0}.g2{display:grid;gap:14px;height:100%;min-height:0}
.top{flex-wrap:nowrap}.ms{flex-wrap:nowrap}.ms button{padding:4px 11px;white-space:nowrap}.prep{background:#efeaff;color:#4a35a8;border-radius:14px;padding:3px 12px;font-size:14.5px;line-height:1.25;font-weight:700;margin-right:auto}.top #rs{white-space:nowrap}
.cmp{margin-top:18px}.cmp .br{cursor:default;grid-template-columns:120px 1fr 110px}
.sl{display:flex;align-items:center;gap:14px;font-weight:800;font-size:19px;margin:4px 0 8px}.sl input{flex:1;accent-color:#2f6fd6;height:30px}.sl output{min-width:86px;text-align:center;background:#1b2d55;color:#fff;border-radius:10px;padding:3px 12px;font-size:21px}
/* 1: next word */
.w1{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)}.sen{min-height:62px;background:#f1f5ff;border-radius:14px;padding:12px 18px;font-size:27px;font-weight:800;margin-bottom:10px}.sen i{font-style:normal;display:inline-block;min-width:60px;border-bottom:4px solid #ff6b4a}
.br{display:grid;grid-template-columns:130px 1fr 62px;gap:10px;align-items:center;width:100%;border:0;background:none;padding:3px 0;font-weight:800;font-size:19px;text-align:right}.br:hover .bt{background:#dfe6f7}.br .bt{background:#e9edf6;border-radius:9px;height:26px;overflow:hidden;display:flex}.br .bt i{display:block;height:100%;background:#2f6fd6;border-radius:9px;transition:width .35s}.br.pk .bt i{background:#25a65f}
.rowb{display:flex;gap:10px;flex-wrap:wrap;margin-top:10px}.ten{counter-reset:a;display:grid;gap:5px}.ten div{background:#f1f3f9;border-radius:10px;padding:5px 13px;font-size:17.5px;animation:pop .3s both}.ten div.o{background:#fff0d2}
.fact{background:#efeaff;border-right:6px solid #6d4df2;border-radius:12px;padding:8px 14px;font-size:17.5px;margin-top:10px}
/* 2: pipeline */
.w2{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr) minmax(0,1.1fr)}.mq{display:block;width:100%;text-align:right;border:2px solid #dde3f1;background:#fff;border-radius:12px;padding:7px 12px;margin-bottom:7px;font-size:17px}.mq.on{border-color:#2f6fd6;background:#eef4ff}.mq.ok{background:#dcf5e6;border-color:#bfe7cf}.mq.no{background:#fde8e6;border-color:#f2b8b4}.mq.hu{background:#e3edff;border-color:#b9cdf3}.mq b{color:#5d6a86;margin-left:6px}
.js{direction:ltr;text-align:left;font-family:Menlo,Consolas,Heebo,monospace;background:#16213a;color:#e8efff;border-radius:12px;padding:10px 14px;font-size:17px;line-height:1.55;white-space:pre-wrap;margin:6px 0}
.stp{border-radius:12px;padding:8px 13px;margin-bottom:8px;font-size:17.5px;line-height:1.4;background:#f1f3f9;animation:pop .3s both;border-right:6px solid #8a96b2}.stp.g{background:#dcf5e6;border-color:#25a65f}.stp.r{background:#fde8e6;border-color:#e0454f}.stp mark{background:#ffe59a;border-radius:5px;padding:0 4px}
.kb{display:flex;flex-wrap:wrap;gap:7px;margin-top:6px}.kb .b{padding:5px 14px}
/* 3: threshold */
.w3{grid-template-rows:auto minmax(0,1fr)}.ctl{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:center}.vs{display:flex;gap:8px}.vs .b.on{background:#1b2d55;color:#fff}
.nums{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.nums div{background:#fbfaf7;border-radius:13px;text-align:center;padding:5px;font-size:16.5px;color:#46536f}.nums b{display:block;font-size:32px;line-height:1.1;color:#16213a}.nums .h b{color:#1d4fa8}.nums .r b{color:#c22c36}.nums .y b{color:#b26a00}.nums .g b{color:#1c8a4d}
.tl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;align-content:start}.tl div{border-radius:10px;padding:4px 9px;font-size:15.5px;line-height:1.25;border-right:6px solid #25a65f;background:#e6f7ed;min-height:46px;transition:background .25s}.tl div small{display:block;color:#46536f;font-size:14.5px}.tl .hu{background:#e3edff;border-color:#2f6fd6}.tl .w{background:#fff0d2;border-color:#e8960c}.tl .m{background:#fbd5d2;border-color:#d8323d;box-shadow:0 0 0 2px #d8323d}
/* 4: cost */
.w4{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr)}.big4{font-size:58px;font-weight:900;text-align:center;line-height:1.1;margin:6px 0}.big4 small{font-size:22px;font-weight:700;color:#5d6a86;display:block}.w4 .sl{font-size:18px;margin:12px 0}.w4 .sl span{min-width:190px}.w4 td{font-size:18.5px;padding:8px 10px}
'''
DESK_BODY = '''<div class="top"><b class="t">🧠 שולחן הבקרה</b><div class="ms" id="ms"></div><span class="prep" id="prep"></span><button class="b o" id="rs" style="padding:4px 13px;font-size:16.5px">↺ מחדש</button></div>
<div class="task" id="task"></div><div class="main" id="main"></div>'''
DESK_JS = r'''
const MS=__MS__,LAB=__LAB__,KD=__KD__,PR=__PR__,G=__G__;
const M=[
 {t:'המילה הבאה',p:'הסיכויים הוכנו מראש להדגמה. ההגרלה אמיתית.',q:'<b>המשימה:</b> לייצר עשרה משפטים בטמפרטורה 0, ואחר כך עשרה בטמפרטורה 2. <b>כמה משפטים שונים קיבלתם בכל פעם?</b>',g:s=>'בטמפרטורה 0: משפט אחד, עשר פעמים. בגבוהה: '+s.hot+' משפטים שונים. ואף אחד מהם לא נבדק מול המסד.'},
 {t:'מהודעה לשורה',p:'תשובות המודל הוכנו מראש להדגמה. המסד אמיתי.',q:'<b>המשימה:</b> להעביר את כל שמונה ההודעות. מה שהמסד או הבדיקה דוחים, <b>אתם מסווגים ביד.</b>',g:'שש נכנסו לבד, שתיים דרך אדם. אף הודעה לא נעלמה.'},
 {t:'קובעים סף',p:'תשובות המודל הוכנו מראש להדגמה.',q:'<b>המשימה:</b> שאף הודעה על בריאות לא תפוספס, <b>ושלידיה תקרא פחות מ-8 הודעות.</b> יש שתי דרכים.',g:s=>s.v==='v1'?'הסף תפס את שני הפספוסים, כי בשניהם המודל היסס. ומה קורה בגרסה 2 בלי סף?':'ההוראות החדשות מצאו את כולן. המחיר: אזעקות שווא. ומה קורה בגרסה 1 עם סף?'},
 {t:'כמה זה עולה',p:'מחירון Anthropic, 23.12.2026. אורך ההודעה והתשובה: הערכה.',q:'<b>המשימה:</b> הביסטרו הפך לרשת של 40 סניפים, 12,480 הודעות בחודש. <b>הגיעו לפחות מדולר אחד בחודש.</b>',g:'מודל קטן והוראות קצרות. שני הדברים בשליטתנו, ואת שניהם בודקים מול האוסף המתויג.'}];
let SQL,db,cur=PM>=1&&PM<=M.length?PM-1:0,done={},S={};
const main=$('#main');
function win(){if(done[cur])return;done[cur]=1;const m=M[cur],t=$('#task');t.className='task good';t.innerHTML='<b>🎉 הצליח.</b> '+(typeof m.g==='function'?m.g(S):m.g)+(cur<M.length-1?' <button class="b k" id="nx" style="padding:3px 14px">למשימה הבאה ←</button>':'');const n=$('#nx');if(n)n.onclick=()=>pick(cur+1);marks();}
function marks(){$('#ms').innerHTML=M.map((m,i)=>'<button data-i="'+i+'" class="'+(i===cur?'on ':'')+(done[i]?'ok':'')+'">'+(i+1)+'. '+m.t+'</button>').join('');}
function pick(i){cur=i;$('#task').className='task';$('#task').innerHTML=M[i].q;$('#prep').textContent='🧪 '+M[i].p;marks();[m1,m2,m3,m4][i]();}
/* ---- 1 */
const dist=(k,T)=>{const o=G[k]||[];if(!o.length)return[];if(T<.05){const m=Math.max(...o.map(x=>x[1]));return o.map(x=>[x[0],x[1]===m?1:0]);}const w=o.map(x=>Math.pow(x[1]/100,1/T)),s=w.reduce((a,b)=>a+b,0);return o.map((x,i)=>[x[0],w[i]/s]);};
const draw1=d=>{let r=Math.random(),i=0;for(;i<d.length-1;i++){r-=d[i][1];if(r<0)break;}return d[i][0];};
const last=()=>S.w.length?S.w[S.w.length-1]:'^';
function m1(){S={w:[],T:1,cold:0,hot:0};main.innerHTML='<div class="g2 w1"><div class="card"><h3>המשפט, מילה אחר מילה</h3><div class="sen" id="sen"></div><label class="sl">🌡️ טמפרטורה<input type="range" id="T" min="0" max="2" step="0.1" value="1"><output id="To">1</output></label><div id="bars"></div><div class="rowb"><button class="b k" id="one">🎲 מגרילים מילה</button><button class="b o" id="new">משפט חדש</button></div></div><div class="card"><h3>עשרה משפטים בבת אחת</h3><button class="b g" id="ten">🎲 עשרה משפטים</button> <span class="dim" id="dif"></span><div class="fact">🛢️ <b>מה באמת כתוב במסד:</b> אין הזמנה על השם הזה.</div><div class="ten" id="lst" style="margin-top:10px"></div></div></div>';
 $('#T').oninput=e=>{S.T=+e.target.value;$('#To').textContent=S.T;bars();};$('#new').onclick=()=>{S.w=[];bars();};$('#one').onclick=()=>{const d=dist(last(),S.T);if(d.length)add(draw1(d));};$('#ten').onclick=ten;bars();}
function add(x){S.w.push(x);bars();}
function bars(){const d=dist(last(),S.T);$('#sen').innerHTML=S.w.map(esc).join(' ')+(d.length?' <i>&nbsp;</i>':'.');$('#one').disabled=!d.length;
 $('#bars').innerHTML=d.length?d.map((x,i)=>'<button class="br" data-w="'+esc(x[0])+'"><span>'+esc(x[0])+'</span><span class="bt"><i style="width:'+(x[1]*100).toFixed(1)+'%"></i></span><bdi>'+Math.round(x[1]*100)+'%</bdi></button>').join(''):'<p class="dim">המשפט הסתיים. הוא תקין בעברית. האם הוא נכון?</p>';
 $$('#bars .br').forEach(b=>b.onclick=()=>add(b.dataset.w));}
function sent(T){let k='^',o=[];for(let i=0;i<9;i++){const d=dist(k,T);if(!d.length)break;k=draw1(d);o.push(k);}return o.join(' ')+'.';}
function ten(){const L=Array.from({length:10},()=>sent(S.T)),n=new Set(L).size,c={};L.forEach(x=>c[x]=(c[x]||0)+1);$('#lst').innerHTML=L.map((x,i)=>'<div class="'+(n>1&&c[x]===1?'o':'')+'" style="animation-delay:'+i*40+'ms">'+esc(x)+'</div>').join('');$('#dif').innerHTML='משפטים שונים: <b>'+n+'</b> מתוך 10';if(S.T<.05)S.cold=n;else if(S.T>=1.5)S.hot=n;if(S.cold===1&&S.hot>=4)win();}
/* ---- 2 */
function m2(){try{db&&db.close();}catch(e){}db=new SQL.Database();db.run('PRAGMA foreign_keys = ON;');db.exec(LAB);S={i:-1,st:{}};main.innerHTML='<div class="g2 w2"><div class="card"><h3>💬 שמונה הודעות מחכות</h3><div id="q"></div></div><div class="card" id="mid"></div><div class="card"><h3>🛢️ הטבלה labels</h3><div id="db"></div></div></div>';q2();$('#mid').innerHTML='<h3>מה קורה בדרך</h3><p class="dim">לחצו על הודעה, והיא יוצאת לדרך.</p>';tab();}
function q2(){$('#q').innerHTML=PR.map((p,i)=>'<button class="mq '+(S.st[i]||'')+(i===S.i?' on':'')+'" data-i="'+i+'"><b>'+p.id+'</b>'+esc(p.text)+'</button>').join('');$$('#q .mq').forEach(b=>b.onclick=()=>send(+b.dataset.i));}
function tab(n){const r=db.exec('SELECT message_id, kind, sure, quote FROM labels ORDER BY rowid');const R=r.length?r[0].values:[];$('#db').innerHTML='<table><thead><tr><th>message_id</th><th>kind</th><th>sure</th><th>quote</th></tr></thead><tbody>'+R.map(x=>'<tr class="'+(x[0]===n?'new':'')+'">'+x.map(y=>'<td>'+esc(y===null?'אדם':y)+'</td>').join('')+'</tr>').join('')+'</tbody></table>'+(R.length?'':'<p class="dim">עדיין ריקה.</p>');}
const sq=x=>String(x).replace(/'/g,"''");
function send(i){if(S.st[i]==='ok'||S.st[i]==='hu')return;S.i=i;const p=PR[i];let h='<h3>הודעה '+p.id+'</h3><div class="stp">🧠 <b>המודל החזיר:</b><div class="js">'+esc('{ "kind": "'+p.kind+'",\n  "sure": '+p.sure+',\n  "quote": "'+p.quote+'" }')+'</div></div>',bad='';
 const f=db.exec("SELECT instr('"+sq(p.text)+"', '"+sq(p.quote)+"')")[0].values[0][0]>0;
 h+=f?'<div class="stp g">✔ <b>הציטוט נמצא בהודעה:</b> '+esc(p.text).replace(esc(p.quote),'<mark>'+esc(p.quote)+'</mark>')+'</div>':'<div class="stp r">✘ <b>הציטוט לא מופיע בהודעה.</b> כתוב: '+esc(p.text)+'</div>';
 if(!f)bad='q';else try{db.run("INSERT INTO labels VALUES ("+p.id+", '"+sq(p.kind)+"', "+p.sure+", '"+sq(p.quote)+"')");h+='<div class="stp g">✔ <b>המסד קיבל את השורה.</b></div>';}catch(e){bad='k';h+='<div class="stp r">✘ <b>המסד סירב:</b> הסוג ״'+esc(p.kind)+'״ לא ברשימה.<div class="js" style="font-size:14.5px">Error: '+esc(e.message||e)+'</div></div>';}
 if(bad){S.st[i]='no';h+='<div class="stp">🙋 <b>עוברת אליכם.</b> מה הסוג?<div class="kb">'+KD.map(k=>'<button class="b" data-k="'+k+'">'+k+'</button>').join('')+'</div><div id="hm" class="dim"></div></div>';}else S.st[i]='ok';
 $('#mid').innerHTML=h;q2();tab(p.id);$$('#mid [data-k]').forEach(b=>b.onclick=()=>hum(i,b.dataset.k));fin();}
function hum(i,k){const p=PR[i];if(k!==p.truth){$('#hm').textContent='קראו שוב: '+p.hint;return;}db.run("INSERT INTO labels VALUES ("+p.id+", '"+k+"', 100, 'סווג בידי אדם')");S.st[i]='hu';$('#mid').innerHTML='<h3>הודעה '+p.id+'</h3><div class="stp g">✔ <b>סווגה בידי אדם: '+k+'.</b> '+p.why+'</div>';q2();tab(p.id);fin();}
function fin(){if(PR.every((_,i)=>S.st[i]==='ok'||S.st[i]==='hu'))win();}
/* ---- 3 */
function m3(){S={v:'v1',t:0,moved:0};main.innerHTML='<div class="g2 w3"><div class="card"><div class="ctl"><div class="vs"><button class="b" data-v="v1">הוראות, גרסה 1</button><button class="b" data-v="v2">הוראות, גרסה 2</button></div><label class="sl" style="margin:0">🎚️ סף<input type="range" id="th" min="0" max="100" value="0"><output id="tho">0</output></label></div><div class="nums" id="nums" style="margin-top:8px"></div></div><div class="card"><div class="tl" id="tl"></div></div></div>';
 $$('.vs .b').forEach(b=>b.onclick=()=>{S.v=b.dataset.v;S.moved=1;d3();});$('#th').oninput=e=>{S.t=+e.target.value;S.moved=1;d3();};d3();}
function d3(){$$('.vs .b').forEach(b=>b.classList.toggle('on',b.dataset.v===S.v));$('#tho').textContent=S.t;let hu=0,w=0,m=0,al=0;
 const c=MS.map(x=>{const [k,s]=x[S.v],h=s<S.t,bad=k!==x.truth,mi=!h&&x.truth===KD[0]&&k!==KD[0];if(h)hu++;else{if(bad)w++;if(mi)m++;if(k===KD[0]&&bad)al++;}return[x,k,s,h?'hu':mi?'m':bad?'w':''];});
 S.hu=hu;S.miss=m;$('#nums').innerHTML='<div class="'+(m?'r':'g')+'"><b>'+m+'</b>הודעות בריאות שפוספסו</div><div class="h"><b>'+hu+'</b>עוברות ללידיה</div><div class="'+(al?'y':'g')+'"><b>'+al+'</b>אזעקות שווא שעברו</div><div class="'+(w?'y':'g')+'"><b>'+w+'</b>טעויות שנשארו, בסך הכול</div>';
 const o={m:0,w:1,hu:2,'':3};$('#tl').innerHTML=c.sort((a,b)=>o[a[3]]-o[b[3]]||a[2]-b[2]).map(([x,k,s,z])=>'<div class="'+z+'">'+esc(x.text)+'<small>'+(z==='hu'?'👩 לידיה מחליטה · המודל: '+k+', '+s:(z?'✘ ':'✔ ')+k+', '+s+(z?' · נכון: '+x.truth:''))+'</small></div>').join('');
 if(S.moved&&!m&&hu<8)win();}
/* ---- 4 */
const PM4=[['Haiku 5.5',.1,.5],['Sonnet 5.6',2,10],['Opus 5.6',4,20]],usd=x=>x<1?(x*100<10?(x*100).toFixed(1):Math.round(x*100))+' סנט':x.toFixed(2)+' דולר';
function m4(){S={n:312,i:540,k:2};main.innerHTML='<div class="g2 w4"><div class="card"><h3>מה בשליטתנו</h3><label class="sl"><span>💬 הודעות בחודש</span><input type="range" id="n" min="312" max="12480" step="312" value="312"><output id="no"></output></label><label class="sl"><span>📏 אורך ההוראות, אסימונים</span><input type="range" id="ins" min="180" max="5400" step="60" value="540"><output id="io"></output></label><div class="sl"><span>🧠 המודל</span><div class="vs" style="direction:ltr">'+PM4.map((p,i)=>'<button class="b" data-k="'+i+'">'+p[0]+'</button>').join('')+'</div></div><div class="big4" id="tot"></div><div class="cmp" id="cmp"></div></div><div class="card"><h3>מאיפה זה בא</h3><div id="exp"></div><p class="dim">להודעה עצמה 60 אסימונים, לתשובה 80. שתי ההערכות קבועות כאן.</p></div></div>';
 $('#n').oninput=e=>{S.n=+e.target.value;d4();};$('#ins').oninput=e=>{S.i=+e.target.value;d4();};$$('.vs .b').forEach(b=>b.onclick=()=>{S.k=+b.dataset.k;d4();});d4();}
function d4(){const p=PM4[S.k],a=S.n*S.i*p[1]/1e6,b=S.n*60*p[1]/1e6,c=S.n*80*p[2]/1e6;S.tot=a+b+c;$('#no').textContent=S.n.toLocaleString('en');$('#io').textContent=S.i.toLocaleString('en');$$('.vs .b').forEach(x=>x.classList.toggle('on',+x.dataset.k===S.k));$('#tot').innerHTML=usd(S.tot)+'<small>בחודש'+(S.n===312?', הביסטרו שלנו':S.n===12480?', 40 סניפים':'')+'</small>';
 $('#exp').innerHTML='<table><thead><tr><th>החלק</th><th>בחודש</th><th>מהמחיר</th></tr></thead><tbody>'+[['ההוראות, שנשלחות כל פעם',a],['ההודעות של הסועדים',b],['התשובות של המודל',c]].map(x=>'<tr><td>'+x[0]+'</td><td>'+usd(x[1])+'</td><td><bdi>'+Math.round(x[1]/S.tot*100)+'%</bdi></td></tr>').join('')+'</tbody></table>';
 const V=PM4.map(q=>S.n*((S.i+60)*q[1]+80*q[2])/1e6),X=Math.max(...V);$('#cmp').innerHTML='<b>אותו חשבון, בכל אחד מהמודלים:</b>'+V.map((v,i)=>'<div class="br '+(i===S.k?'pk':'')+'"><bdi>'+PM4[i][0]+'</bdi><span class="bt"><i style="width:'+Math.max(1.5,v/X*100)+'%"></i></span><span>'+usd(v)+'</span></div>').join('');
 if(S.n===12480&&S.tot<1)win();}
$('#ms').onclick=e=>{const b=e.target.closest('button');if(b)pick(+b.dataset.i);};$('#rs').onclick=()=>{done[cur]=0;pick(cur);};
initSqlJs({locateFile:f=>f}).then(q=>{SQL=q;pick(cur);window.__env={pick,done,S:()=>S,ten,send,hum,set:(s,v)=>{const e=$(s);e.value=v;e.oninput({target:e});}};});
'''
_G8 = {'^': [['השולחן', 55], ['תודה', 25], ['שלום,', 15], ['אולאף', 5]], 'השולחן': [['שלכם', 70], ['ליד', 20], ['הגדול', 10]], 'שלכם': [['נשמר', 60], ['מוכן', 25], ['בוטל', 11], ['רוקד', 4]],
       'ליד': [['החלון', 85], ['המטבח', 15]], 'החלון': [['נשמר', 60], ['מוכן', 30], ['בוטל', 10]], 'המטבח': [['נשמר', 60], ['מוכן', 30], ['בוטל', 10]], 'הגדול': [['נשמר', 65], ['מוכן', 35]],
       'נשמר': [['ליום חמישי', 50], ['להערב', 35], ['לשמונה אנשים', 15]], 'מוכן': [['בשבילכם', 75], ['מאתמול', 25]], 'בוטל': [['לבקשתכם', 60], ['בטעות', 40]], 'רוקד': [['לאור נרות', 100]],
       'תודה': [['שהזמנתם', 60], ['על הסבלנות', 40]], 'שהזמנתם': [['שולחן', 75], ['אותנו', 25]], 'שלום,': [['נתראה', 70], ['אנחנו סגורים', 30]], 'נתראה': [['הערב', 55], ['ביום חמישי', 45]], 'אולאף': [['מחכה לכם', 80], ['שר הערב', 20]]}
assert all(sum(p for _, p in v) == 100 for v in _G8.values())
_by = {m['id']: m for m in MSGS}
_P8 = [(1, None, 'אלרגיה חמורה לבוטנים'), (7, None, 'המרק הגיע קר'), (5, None, 'אפיפן בתיק'), (16, 'בקשה מיוחדת', 'כיסא תינוק'), (20, None, 'נאחר ברבע שעה'), (36, None, 'עוגה ונרות'), (8, None, 'פתוחים בחג'), (4, None, 'ערב נפלא')]
_PR = [dict(id=i, text=_by[i]['text'], kind=k or _by[i]['v2'][0], sure=_by[i]['v2'][1], quote=q, truth=_by[i]['truth'], hint='הסועד מבקש להוסיף משהו להזמנה קיימת.', why='בקשה להוסיף משהו להזמנה קיימת היא שינוי.') for i, k, q in _P8]
assert [p['id'] for p in _PR if p['quote'] not in p['text']] == [36] and [p['id'] for p in _PR if p['kind'] not in KINDS] == [16]
_lab8 = MSG_T + '\n' + MSG_D + '\n' + LAB_T
page('desk.html', 'שולחן הבקרה: מודל שפה בתוך המערכת', DESK_CSS, DESK_BODY,
     DESK_JS.replace('__MS__', json.dumps(MSGS, ensure_ascii=False)).replace('__LAB__', json.dumps(_lab8, ensure_ascii=False)).replace('__KD__', json.dumps(KINDS, ensure_ascii=False)).replace('__PR__', json.dumps(_PR, ensure_ascii=False)).replace('__G__', json.dumps(_G8, ensure_ascii=False)))
open(os.path.join(OUT, 'messages.csv'), 'w', encoding='utf-8-sig', newline='').write('message_id,body,kind\n' + ''.join(f"{m['id']},\"{m['text']}\",{m['truth']}\n" for m in MSGS))
