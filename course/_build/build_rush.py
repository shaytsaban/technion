# The live page of meeting 7: a real PostgreSQL in the browser (PGlite), with buttons. Run: python3 build_rush.py  ->  ../lab/rush.html, ../lab/bistro-rush.sql
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
_e = R('build_envs.py'); exec(_e[_e.index('CSS = r'):_e.index('def page(')])
exec(R('data_rush.py'))
CSS2 = '''
.main{grid-template-columns:330px minmax(0,1fr) minmax(0,1fr)}
.act{display:flex;flex-direction:column;gap:8px}.act h3{margin:0}.act .b small{white-space:pre-wrap;font-size:13.5px;line-height:1.35}
.tb{margin-bottom:12px}.tb b.n{display:inline-block;font-family:Menlo,Consolas,monospace;font-size:16.5px;color:#1d4fa8;margin-bottom:4px;direction:ltr}.tb b.n i{font-style:normal;font-family:Heebo,Arial;color:#5d6a86;font-weight:600;margin-inline-start:8px}
td.hot{background:#fff0d2;font-weight:800;font-size:21px}td.neg{background:#fde8e6;color:#a3222b;font-weight:900;font-size:21px}
.lg{border-right:6px solid #25a65f;background:#fbfcff;border-radius:10px;padding:7px 11px;margin-bottom:8px;animation:pop .3s both}.lg.e{border-right-color:#e0454f;background:#fff5f4}.lg pre{margin:0;direction:ltr;text-align:left;white-space:pre-wrap;font:600 14px/1.45 Menlo,Consolas,monospace;color:#1b2d55}.lg p{margin:5px 0 0;font-size:16.5px;font-weight:700;line-height:1.35}.lg.e p{color:#a3222b}.lg p bdi{font-family:Menlo,Consolas,monospace;font-size:14px;font-weight:600;display:block;text-align:left}
.lg .w{font-size:15.5px;font-weight:800;color:#5d6a86;margin:0 0 3px}
.gl{display:flex;gap:8px;flex-wrap:wrap;margin-top:6px}.gl span{background:#fff;border:2px solid #e4dccd;border-radius:20px;padding:2px 13px;font-size:16.5px;font-weight:700;color:#5d6a86}.gl span.ok{background:#dcf5e6;border-color:#25a65f;color:#0d5c30}.gl span.ok::before{content:'✔ '}
.load{position:fixed;inset:0;background:rgba(246,242,234,.96);display:grid;place-items:center;text-align:center;font-size:23px;font-weight:700;z-index:9;padding:30px}.load b{display:block;font-size:30px;margin-bottom:8px}.load[hidden]{display:none}
textarea{width:100%;flex:1;min-height:200px;direction:ltr;text-align:left;font:500 14.5px/1.5 Menlo,Consolas,monospace;border:2px solid #cdd5ea;border-radius:12px;padding:10px;resize:none}
.main.desk{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)}.ck{display:grid;grid-template-columns:34px 1fr;gap:4px 8px;padding:8px 10px;border-radius:11px;background:#f1f3f9;margin-bottom:7px;font-size:17.5px;font-weight:700}.ck small{grid-column:2;font-size:16px;font-weight:500;color:#5d6a86;line-height:1.35}.ck.ok{background:#dcf5e6}.ck.no{background:#fde8e6}
.rowb{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}.dkc{display:flex;flex-direction:column}
@media(max-width:900px){html,body{height:auto}body{overflow:auto}.main,.main.desk,.two{grid-template-columns:minmax(0,1fr)!important}.num,.wk{grid-template-columns:repeat(2,1fr)!important}.srv{grid-template-columns:minmax(0,1fr)!important}.card{overflow-x:auto}}
'''
BODY = '''<div class="top"><b class="t">🐟 הערב של הדג</b><div class="ms" id="ms"></div><button class="b o" id="rs" style="margin-right:auto;padding:4px 13px;font-size:16.5px">↺ מתחילים מחדש</button></div>
<div class="task" id="task"></div><div class="main" id="main"></div>
<div class="load" id="load"><div><b>מעלים מסד PostgreSQL אמיתי</b>כמה שניות, רק בפעם הראשונה. הכול רץ בדפדפן שלכם.</div></div>'''
JS = r'''
const Q=__Q__;
const V='0.6.4',CDN=['https://cdn.jsdelivr.net/npm/@electric-sql/pglite@'+V+'/dist/index.js','https://unpkg.com/@electric-sql/pglite@'+V+'/dist/index.js'];
let db,cur=1,done={},F={},busy=false;
const HE=[[/violated by some row/,'יש כבר שורה שמפרה את הכלל. קודם מתקנים את הנתונים, ואז מוסיפים אותו.'],[/no_ghost_fish|stock_not_negative|violates check constraint "stock/,'המלאי לא יכול לרדת מתחת לאפס. כל הפקודה בוטלה, גם שורת ההזמנה.'],[/permission denied for table (\w+)/,(m)=>'אין הרשאה לגעת ישירות בטבלה '+m[1]+'.'],[/המנה לא זמינה/,'הפרוצדורה עצרה: המנה מסומנת כלא זמינה.'],[/already exists/,'זה כבר מותקן. אין צורך פעמיים.'],[/does not exist/,'הדבר הזה לא קיים במסד.'],[/syntax error/,'המסד לא הבין את הקוד. בדקו שהעתקתם את כולו, בלי מילות הסבר.']];
const he=m=>{for(const[r,t]of HE){const x=r.exec(m);if(x)return typeof t==='function'?t(x):t;}return'המסד סירב.';};
const T={fish:async()=>{const r=await db.query('SELECT left_qty FROM stock WHERE dish_id=3');return r.rows[0].left_qty},n:async()=>(await db.query('SELECT count(*)::int c FROM order_items')).rows[0].c};
async function fresh(){await db.exec('ROLLBACK');await db.exec('RESET ROLE; DROP SCHEMA public CASCADE; CREATE SCHEMA public;');}
async function run(sql,who,role){let ok=true,msg='',rows=null;try{if(role)await db.exec('SET ROLE '+role);const r=await db.exec(sql,{rowMode:'array'});const l=r[r.length-1];if(l&&l.fields&&l.fields.length)rows=l;}catch(e){ok=false;msg=e.message;}finally{if(role)await db.exec('RESET ROLE');}
 log(sql,who,ok,msg,rows);return{ok,msg,rows};}
function log(sql,who,ok,msg,rows){const L=$('#log');if(!L)return;const d=document.createElement('div');d.className='lg'+(ok?'':' e');let t='';if(rows){t='<table style="margin-top:6px"><tr>'+rows.fields.map(f=>'<th><bdi>'+esc(f.name)+'</bdi></th>').join('')+'</tr>'+rows.rows.map(r=>'<tr>'+r.map(v=>'<td><bdi>'+esc(v)+'</bdi></td>').join('')+'</tr>').join('')+'</table>';}
 if(MI[cur].desk&&ok)sql=sql.split('\n').slice(0,3).join('\n')+'\n...';
 d.innerHTML=(who?'<div class="w">'+who+'</div>':'')+'<pre>'+esc(sql)+'</pre>'+(ok?(t||'<p>✔ בוצע</p>'):'<p>✘ '+esc(he(msg))+'<bdi>ERROR: '+esc(msg)+'</bdi></p>');L.prepend(d);}
const DN={1:'פסטה',2:'סלט',3:'דג',4:'מרק',5:'סטייק',6:'קינוח'},CH={26:'לידיה',17:'יוסי',90:'האתר',91:'משלוחים'};
let lastN=0;
async function tables(){const M=MI[cur];if(!$('#tb'))return;const it=(await db.query('SELECT i.item_id,i.order_id,i.dish_id,i.quantity,i.price_paid,o.waiter_id FROM order_items i JOIN orders o USING(order_id) ORDER BY item_id')).rows,st=(await db.query('SELECT dish_id,left_qty FROM stock ORDER BY dish_id')).rows,want=M.stock||[3];
 let h='<div class="tb"><b class="n">order_items<i>מה הוזמן</i></b><table><tr><th>שורה</th><th>הזמנה</th><th>מנה</th><th>כמות</th><th>מחיר</th></tr>'+(it.length?it.map((r,i)=>'<tr class="'+(i>=lastN?'new':'')+'"><td>'+r.item_id+'</td><td>'+r.order_id+' '+(CH[r.waiter_id]||'')+'</td><td>'+DN[r.dish_id]+'</td><td>'+r.quantity+'</td><td>'+(+r.price_paid)+'</td></tr>').join(''):'<tr><td colspan="5" class="dim">עוד אין שורות</td></tr>')+'</table></div>';
 h+='<div class="tb"><b class="n">stock<i>מה נשאר</i></b><table><tr><th>מנה</th><th>נשארו</th></tr>'+st.filter(r=>want.includes(r.dish_id)).map(r=>'<tr><td>'+DN[r.dish_id]+'</td><td class="'+(r.left_qty<0?'neg':r.dish_id===3?'hot':'')+'"><bdi>'+r.left_qty+'</bdi></td></tr>').join('')+'</table></div>';
 if(M.price){const p=(await db.query('SELECT dish_id,price,available FROM dishes WHERE dish_id IN (1,3,4) ORDER BY dish_id')).rows;h+='<div class="tb"><b class="n">dishes<i>התפריט</i></b><table><tr><th>מנה</th><th>מחיר</th><th>זמינה</th></tr>'+p.map(r=>'<tr><td>'+DN[r.dish_id]+'</td><td>'+(+r.price)+'</td><td>'+(r.available?'כן':'לא')+'</td></tr>').join('')+'</table></div>';}
 if(M.log){const p=(await db.query('SELECT dish_id,old_price,new_price,changed_by FROM price_log ORDER BY log_id')).rows;h+='<div class="tb"><b class="n">price_log<i>היומן</i></b><table><tr><th>מנה</th><th>היה</th><th>נהיה</th><th>מי</th></tr>'+(p.length?p.map(r=>'<tr class="new"><td>'+DN[r.dish_id]+'</td><td>'+(+r.old_price)+'</td><td>'+(+r.new_price)+'</td><td><bdi>'+esc(r.changed_by)+'</bdi></td></tr>').join(''):'<tr><td colspan="4" class="dim">היומן ריק</td></tr>')+'</table></div>';}
 $('#tb').innerHTML=h;lastN=it.length;}
const has=async t=>(await db.query("SELECT 1 FROM pg_trigger WHERE tgname=$1",[t])).rows.length>0;
const S=(o,d,q)=>`INSERT INTO order_items (order_id, dish_id, quantity, price_paid)\nVALUES (${o}, ${d}, ${q}, ${({1:62,2:44,3:96})[d]});`;
const MI={
1:{n:'הטריגר',log:true,setup:[Q.base,Q.olaf],t:'לידיה מוכרת דגים. גרמו למסד לעדכן את המלאי לבד, גם כשמוכרים וגם כשמבטלים.',
 g:['ראיתם שהמלאי לא זז','מכירה הורידה את המלאי','ביטול החזיר','המחיר נרשם ביומן'],
 b:[['sell','🧑‍🍳 לידיה מוכרת 2 דגים','',S(1301,3,2)],['tr1','⚡ מתקינים: מכירה מורידה מלאי','k','CREATE TRIGGER stock_down\nAFTER INSERT ON order_items'],['del','❌ מבטלים את השורה האחרונה','r','DELETE FROM order_items'],['tr2','⚡ מתקינים: ביטול מחזיר למלאי','k','CREATE TRIGGER stock_up\nAFTER DELETE ON order_items'],['tr3','⚡ מתקינים: יומן מחירים','k','CREATE TRIGGER price_history\nAFTER UPDATE OF price ON dishes'],['px','🖍️ אולאף משנה את מחיר הדג','o','UPDATE dishes SET price = 69']],
 async do(k){const a=await T.fish();
  if(k==='sell'){const h=await has('stock_down');await run(S(1301,3,2),'לידיה, שולחן 4');const b=await T.fish();if(!h&&b===a)F.a=1;if(h&&b===a-2)F.b=1;}
  if(k==='tr1')await run(Q.fn_down+'\n\n'+Q.tr_down,'רון');if(k==='tr2')await run(Q.fn_up+'\n\n'+Q.tr_up,'רון');if(k==='tr3')await run(Q.fn_log+'\n\n'+Q.tr_log,'רון');
  if(k==='del'){const r=(await db.query('SELECT max(item_id) m FROM order_items')).rows[0].m;if(r===null){say('אין מה לבטל: עוד לא נמכר כלום.');return;}await run('DELETE FROM order_items WHERE item_id = '+r+';','לידיה');if(await T.fish()>a)F.c=1;else say('השורה נמחקה, והמלאי לא זז. מי מחזיר את הדגים?');}
  if(k==='px'){const p=+(await db.query('SELECT price FROM dishes WHERE dish_id=3')).rows[0].price===96?69:96;await run('UPDATE dishes SET price = '+p+'\nWHERE dish_id = 3;','אולאף',"olaf");if(await has('price_history'))F.d=1;else say('המחיר השתנה, ואף אחד לא רשם מה היה קודם.');}}},
2:{n:'מי מוריד פעמיים?',setup:[Q.base,Q.fn_down,Q.tr_down,Q.tr_old],t:'מוכרים דג אחד, והמלאי יורד בשניים. מצאו מי עושה את זה, ותקנו.',
 g:['ראיתם את הירידה הכפולה','מצאתם את הרשימה','דג אחד מוריד אחד'],
 b:[['one','🐟 מוכרים דג אחד','',S(1302,3,1)],['ls','🔎 אילו טריגרים יש על הטבלה?','k',Q.find],['d1','🗑️ מוחקים את stock_down','r','DROP TRIGGER stock_down ON order_items;'],['d2','🗑️ מוחקים את temp_fix_2','r','DROP TRIGGER temp_fix_2 ON order_items;']],
 async do(k){const a=await T.fish();if(k==='one'){await run(S(1302,3,1),'יוסי, שולחן 6');const d=a-await T.fish();if(d===2)F.a=1;if(d===1)F.c=1;if(d===0)say('עכשיו אף אחד לא מוריד. מחקתם את שניהם: לחצו ״מתחילים מחדש״.');}
  if(k==='ls'){await run(Q.find,'רון');F.b=1;}if(k==='d1')await run('DROP TRIGGER stock_down ON order_items;','רון');if(k==='d2')await run('DROP TRIGGER temp_fix_2 ON order_items;','רון');}},
3:{n:'הדג האחרון',setup:[Q.base,Q.fn_down,Q.tr_down,'UPDATE stock SET left_qty = 1 WHERE dish_id = 3;'],t:'נשאר דג אחד. שלושה בדקו, ושלושתם ראו 1. מה קורה כשכולם לוחצים ״שלח״?',
 g:['בלי כלל: מלאי במינוס','הוספתם כלל','עם כלל: רק אחד קיבל'],
 b:[['all','👆 שלושתם לוחצים ״שלח״','',"INSERT ... (1301, 3, 1, 96);\nINSERT ... (1303, 3, 1, 96);\nINSERT ... (1304, 3, 1, 96);"],['one','↺ מחזירים את הערב לאחור: שוב דג אחד','o','DELETE FROM order_items; UPDATE stock SET left_qty = 1'],['rule','🚧 מוסיפים כלל: אין דג במינוס','k',Q.rule]],
 async do(k){if(k==='rule'){const r=await run(Q.rule,'רון');if(r.ok)F.b=1;else if(/violated by some row/.test(r.msg))say('המלאי כבר במינוס, והמסד לא מקבל כלל שהנתונים מפרים. קודם מחזירים לדג אחד.');}
  if(k==='one'){await db.exec('ALTER TABLE order_items DISABLE TRIGGER ALL; DELETE FROM order_items; UPDATE stock SET left_qty=1 WHERE dish_id=3; ALTER TABLE order_items ENABLE TRIGGER ALL;');lastN=0;log('DELETE FROM order_items;\nUPDATE stock SET left_qty = 1 WHERE dish_id = 3;','מחזירים לאחור',true,'');}
  if(k==='all'){if(await T.fish()!==1){say('קודם מחזירים לדג אחד.');return;}let n=0;for(const[o,w]of[[1301,'לידיה, שולחן 4'],[1303,'האתר'],[1304,'חברת המשלוחים']])if((await run(S(o,3,1),w)).ok)n++;if(n===3)F.a=1;if(n===1)F.c=1;}}},
4:{n:'הפרוצדורה',price:true,stock:[1,3],setup:[Q.base,Q.fn_down,Q.tr_down,Q.rule,Q.proc,Q.grants],t:'שלושה מסכים, פקודה אחת: CALL. נסו למכור, לשנות מחיר, ולתת לחברת המשלוחים לחטט.',
 g:['שלושה ערוצים, קוד אחד','המרק נחסם','מחיר חדש הגיע לכולם','הדלת סגורה, החלון פתוח'],
 b:[['t','📱 הטאבלט: דג אחד לשולחן 4','','CALL add_dish(1301, 3, 1);'],['w','💻 האתר: שתי פסטות','','CALL add_dish(1303, 1, 2);'],['d','🛵 המשלוחים: דג אחד','','CALL add_dish(1304, 3, 1);'],['m','🥣 הטאבלט: מרק, שאזל','','CALL add_dish(1301, 4, 1);'],['p','🖍️ אולאף: הדג עולה 99','k','UPDATE dishes SET price = 99\nWHERE dish_id = 3;'],['h','🛵 המשלוחים מנסים: דג בשקל','r','UPDATE dishes SET price = 1\nWHERE dish_id = 3;']],
 async do(k){const c={t:['CALL add_dish(1301, 3, 1);','הטאבלט'],w:['CALL add_dish(1303, 1, 2);','האתר'],d:['CALL add_dish(1304, 3, 1);','חברת המשלוחים','delivery'],m:['CALL add_dish(1301, 4, 1);','הטאבלט'],p:['UPDATE dishes SET price = 99\nWHERE dish_id = 3;','אולאף'],h:['UPDATE dishes SET price = 1\nWHERE dish_id = 3;','חברת המשלוחים','delivery']}[k];const r=await run(...c);
  if(r.ok&&'twd'.includes(k)){F[k]=1;if(F.t&&F.w&&F.d)F.a=1;if(F.np&&k!=='w')F.c=1;}if(k==='m'&&!r.ok)F.b=1;if(k==='p')F.np=1;if(k==='h'&&!r.ok){F.hh=1;}if(F.hh&&F.d)F.dd=1;}},
5:{n:'שולחן העבודה',desk:'b',setup:[Q.base],t:'העתיקו את הבקשה, הדביקו אותה בעוזר ה-AI שלכם, והחזירו לכאן את הקוד. חמש בדיקות יגידו אם הוא עובד.'},
6:{n:'לבית: העמותה',desk:'a',setup:[Q.amuta],t:'אותה עבודה על העמותה: 5 חבילות לרחוב האורנים, והרבה מתנדבים שלוחצים יחד. כתבו בקשה, הדביקו את הקוד, ובדקו.'}};
/* the tests of a pasted answer: every one runs inside a transaction that is rolled back */
const TST={b:[
 ['מכירה של 2 דגים מורידה 2','12, ואחרי המכירה 10',async()=>{await db.exec(S(1301,3,2));return[await T.fish(),10]}],
 ['ביטול מחזיר','12, 10, ושוב 12',async()=>{await db.exec(S(1301,3,2));await db.exec('DELETE FROM order_items');return[await T.fish(),12]}],
 ['שינוי כמות מ-2 ל-3 מוריד עוד 1','12, 10, ואז 9',async()=>{await db.exec(S(1301,3,2));await db.exec('UPDATE order_items SET quantity = 3');return[await T.fish(),9]}],
 ['13 דגים כשיש 12: הכול נדחה','נשארים 12, ואין שורה',async()=>{let e=0;await db.exec('SAVEPOINT a');try{await db.exec(S(1301,3,13));}catch(x){e=1;await db.exec('ROLLBACK TO a');}return[e?await T.fish()+' / '+await T.n():'ההזמנה התקבלה','12 / 0']}],
 ['מנה אחרת לא מושפעת','40 פסטות נשארות 40',async()=>{await db.exec(S(1301,3,2));return[(await db.query('SELECT left_qty FROM stock WHERE dish_id=1')).rows[0].left_qty,40]}]],
a:(()=>{const L=async()=>(await db.query('SELECT parcels_left FROM deliveries WHERE delivery_id=1')).rows[0].parcels_left,I=(v,p)=>`INSERT INTO signups (delivery_id, volunteer_id, parcels) VALUES (1, ${v}, ${p})`,C=async()=>(await db.query('SELECT count(*)::int c FROM signups')).rows[0].c;return[
 ['הרשמה ל-2 חבילות מורידה 2','5, ואחרי ההרשמה 3',async()=>{await db.exec(I(1,2));return[await L(),3]}],
 ['ביטול הרשמה מחזיר','5, 3, ושוב 5',async()=>{await db.exec(I(1,2));await db.exec('DELETE FROM signups');return[await L(),5]}],
 ['שינוי מ-2 ל-1 מחזיר חבילה','5, 3, ואז 4',async()=>{await db.exec(I(1,2));await db.exec('UPDATE signups SET parcels = 1');return[await L(),4]}],
 ['המתנדב השישי נדחה','נשארו 0, ורשומים 5',async()=>{let e=0;for(let i=0;i<6;i++){await db.exec('SAVEPOINT a');try{await db.exec(I(1+i,1));}catch(x){e++;await db.exec('ROLLBACK TO a');}}return[await L()+' / '+await C(),'0 / 5']}],
 ['רחוב אחר לא מושפע','ברחוב הגפן נשארות 3',async()=>{await db.exec(I(1,2));return[(await db.query('SELECT parcels_left p FROM deliveries WHERE delivery_id=2')).rows[0].p,3]}]]})()};
async function tests(w){const out=[];for(const[t,ex,f]of TST[w]){let r;await db.exec('BEGIN');try{const[g,x]=await f();r={ok:String(g)===String(x),g};}catch(e){r={ok:false,g:e.message};}await db.exec('ROLLBACK');out.push({t,ex,...r});}return out;}
function say(t){const e=$('#task');e.classList.remove('good');e.querySelector('.x').textContent=t;}
function goals(){const M=MI[cur];if(!M.g)return;const k=cur===4?['a','b','c','dd']:['a','b','c','d'],on=M.g.map((_,i)=>!!F[k[i]]);$('#task .gl').innerHTML=M.g.map((t,i)=>'<span class="'+(on[i]?'ok':'')+'">'+t+'</span>').join('');if(on.every(Boolean)){done[cur]=1;$('#task').classList.add('good');$('#task .x').textContent='כל המשימות הושלמו. חוזרים למצגת, או ממשיכים לנסות.';tabs();}}
function tabs(){$('#ms').innerHTML=Object.keys(MI).map(k=>'<button data-m="'+k+'" class="'+(+k===cur?'on ':'')+(done[k]?'ok':'')+'">'+MI[k].n+'</button>').join('');}
async function open(m){if(busy)return;busy=true;try{await open1(m);}finally{busy=false;}}
async function open1(m){cur=m;F={};lastN=0;const M=MI[m];tabs();$('#task').className='task';$('#task').innerHTML='<span class="x"></span><div class="gl"></div>';say(M.t);
 $('#main').className='main'+(M.desk?' desk':'');
 $('#main').innerHTML=M.desk?`<div class="card dkc"><h3>הקוד שקיבלתם</h3><textarea id="code" spellcheck="false" placeholder="-- כאן מדביקים את הקוד של העוזר" aria-label="הקוד שקיבלתם"></textarea><div class="rowb"><button class="b k" id="go">▶ מריצים ובודקים</button><button class="b" id="cp">📋 מעתיקים את ${M.desk==='b'?'הבקשה הראשונה':'מבנה הטבלאות'}</button>${M.desk==='b'?'<button class="b" id="cp2" disabled>📋 הבקשה המלאה</button><button class="b o" id="sm">אין לי עוזר פתוח: קוד לדוגמה</button>':''}</div></div><div class="card"><h3>הבדיקות</h3><div id="ck">${TST[M.desk].map(x=>'<div class="ck"><span>▫️</span><span>'+x[0]+'</span><small>'+x[1]+'</small></div>').join('')}</div><div id="log"></div></div>`
 :`<div class="card act"><h3>מה עושים?</h3>${M.b.map(b=>'<button class="b '+b[2]+'" data-a="'+b[0]+'">'+b[1]+'<small>'+esc(b[3])+'</small></button>').join('')}</div><div class="card" id="tb"></div><div class="card"><h3>מה נשלח למסד, ומה הוא ענה</h3><div id="log"><p class="dim">כל לחיצה תופיע כאן, עם הפקודה האמיתית.</p></div></div>`;
 await fresh();for(const s of M.setup)await db.exec(s);if(m===3||m===4)await db.exec("INSERT INTO orders VALUES (1304,90,91,9,'2027-01-07 20:46')");await tables();goals();}
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b||busy||!db)return;if(b.dataset.m){open(+b.dataset.m);return;}if(b.id==='rs'){open(cur);return;}
 const M=MI[cur];if(b.dataset.a){busy=true;try{const d=$('#log .dim');if(d)d.remove();say(M.t);await M.do(b.dataset.a);await tables();goals();}finally{busy=false;}return;}
 if(b.id==='cp'||b.id==='cp2'){const lb=b.id==='cp2'?'📋 הבקשה המלאה':M.desk==='b'?'📋 מעתיקים את הבקשה הראשונה':'📋 מעתיקים שוב';F.v=b.id==='cp2'?2:1;const t=M.desk==='b'?(F.v===2?Q.prompt2:Q.prompt):'PostgreSQL. אלה הטבלאות שלי:\n\n'+Q.amuta.split('INSERT')[0]+'\nמה שאני צריך: ';try{await navigator.clipboard.writeText(t);b.textContent='✔ הועתק';}catch(x){$('#code').value=t;b.textContent='הבקשה הונחה בחלון. העתיקו משם';}setTimeout(()=>{b.textContent=lb;},2600);}
 if(b.id==='sm')$('#code').value=F.v===2?Q.sample2:Q.sample;
 if(b.id==='go'){const c=$('#code').value.trim().replace(/^```\w*|```$/gm,'');if(!c){say('עוד אין קוד. מדביקים, ואז מריצים.');return;}busy=true;try{$('#log').innerHTML='';await fresh();for(const s of M.setup)await db.exec(s);const r=await run(c,'הקוד שלכם');await db.exec(r.ok?'COMMIT':'ROLLBACK');
  if(r.ok){const R=await tests(M.desk);$('#ck').innerHTML=R.map(x=>'<div class="ck '+(x.ok?'ok':'no')+'"><span>'+(x.ok?'✔':'✘')+'</span><span>'+x.t+'</span><small>'+(x.ok?x.ex:'ציפינו: '+x.ex+'. קיבלנו: <bdi>'+esc(x.g)+'</bdi>')+'</small></div>').join('');const n=R.filter(x=>x.ok).length;F.n=n;if($('#cp2'))$('#cp2').disabled=false;if(n===R.length){done[cur]=1;tabs();$('#task').classList.add('good');$('#task .x').textContent='חמש מתוך חמש. עכשיו אפשר לומר שזה עובד.';}else if(M.desk==='b'&&n===4&&!R[2].ok)say('4 מתוך 5. הבקשה הראשונה לא הזכירה שינוי של כמות, והקוד עשה מה שביקשנו. מעתיקים את הבקשה המלאה, ובודקים שוב.');else say(n+' מתוך '+R.length+' עברו. מה חסר? מעתיקים לעוזר את הבדיקה שנכשלה, ומבקשים תיקון.');}
  else say('הקוד לא רץ. ההודעה של המסד מתחת לבדיקות: מעתיקים אותה לעוזר.');}finally{busy=false;}}});
(async()=>{let P;for(const u of CDN){try{P=(await import(u)).PGlite;break;}catch(e){}}if(!P){$('#load').innerHTML='<div><b>המסד לא נטען</b>צריך חיבור לאינטרנט. רעננו את הדף, או חזרו למצגת: כל התוצאות מופיעות שם.</div>';return;}
 db=new P();await db.waitReady;await db.exec(Q.roles);await open(MI[PM]?PM:1);$('#load').hidden=true;window.__rush={db,open,get F(){return F},get cur(){return cur},get busy(){return busy}};})();
'''
Q = dict(base=RUSH_BASE, fn_down=FN_DOWN, tr_down=TR_DOWN, fn_up=FN_UP, tr_up=TR_UP, fn_log=FN_LOG, tr_log=TR_LOG, tr_old=TR_OLD, find=FIND_TR, rule=RULE, proc=PROC, grants=GRANTS, roles=ROLES, olaf=ROLE_OLAF, amuta=AMUTA, prompt=PROMPT, prompt2=PROMPT2, sample=SAMPLE, sample2=SAMPLE2)
out = SHELL % dict(title='הערב של הדג | PostgreSQL בדפדפן', css=CSS + CSS2, body=BODY, js=JS.replace('__Q__', json.dumps(Q, ensure_ascii=False).replace('</', '<\\/')), sql='')
SQLF = f"""-- הביסטרו, הערב של הדג. PostgreSQL. כל הנתונים בדויים.
-- איפה מריצים: בפרויקט ניסוי חדש ב-Supabase, במסך SQL Editor, או בכל PostgreSQL מגרסה 15.
-- הקובץ בונה את הטבלאות, הטריגרים, הכלל והפרוצדורה מהמפגש. הבדיקות בסוף, כהערות.
-- להרצה חוזרת, רק בפרויקט ניסוי: מורידים את המקפים משלוש השורות הבאות.
-- DROP PROCEDURE IF EXISTS add_dish;
-- DROP TABLE IF EXISTS price_log, stock, order_items, orders, dishes, dining_tables, shifts, waiters CASCADE;
-- DROP FUNCTION IF EXISTS take_from_stock, return_to_stock, fix_stock, log_price, bill_total;

{RUSH_BASE}

-- חלק 1: שלושה טריגרים על המלאי, ואחד על המחיר
{FN_DOWN}
{TR_DOWN}
{FN_UP}
{TR_UP}
{FN_QTY}
{TR_QTY}
{FN_LOG}
{TR_LOG}

-- חלק 2: הכלל
{RULE}

-- חלק 3: פרוצדורה, ופונקציה שמחזירה תשובה
{PROC}
{BILL}

-- בדיקות: מסמנים שורה אחת, בלי המקפים שבתחילתה, ולוחצים Run. לפי הסדר.
-- CALL add_dish(1301, 1, 2);
-- CALL add_dish(1301, 3, 1);
-- SELECT left_qty FROM stock WHERE dish_id = 3;   -- 11
-- SELECT bill_total(1301);                        -- 220
-- UPDATE dishes SET price = 69 WHERE dish_id = 3;
-- SELECT old_price, new_price, changed_at AT TIME ZONE 'Asia/Jerusalem' AS changed_at, changed_by FROM price_log;
"""
exec(R('build_lb.py'))
for x, n in ((out, 'rush.html'), (SQLF, 'bistro-rush.sql'), (LB, 'lb.html')):
    for bad in ('—', '־', '–', '…'): assert bad not in x, (n, bad, x[x.find(bad) - 60:x.find(bad) + 20])
    open(os.path.join(H, '..', 'lab', n), 'w', encoding='utf8').write(x)
    print(n, len(x))
