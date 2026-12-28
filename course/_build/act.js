/* ===== activities: sorter, order, pick, compose, hands-on timer, text checker ===== */
const say=(fb,ok,html)=>{fb.classList.remove('good','wrong','half');if(ok===true)fb.classList.add('good');else if(ok===false)fb.classList.add('wrong');else if(ok==='half')fb.classList.add('half');fb.innerHTML=html;};
const plainT=h=>{const d=document.createElement('div');d.innerHTML=h;return d.textContent;};

/* sorter: each row has one right answer */
$$('.sorter').forEach(b=>{const rows=$$('.srow',b),fb=$('.fbbar',b),sc=$('.score',b);
 const upd=()=>{const d=rows.filter(r=>r.classList.contains('solved')).length;sc.textContent=d+' / '+rows.length;if(d===rows.length){b.classList.add('solved');say(fb,true,'כל השורות נכונות. '+fb.innerHTML);}};
 rows.forEach(r=>{const a=+r.dataset.a;$$('.so',r).forEach(o=>o.addEventListener('click',()=>{if(r.classList.contains('solved'))return;const i=+o.dataset.i;
  if(i===a){o.classList.add('ok');r.classList.add('solved');$$('.so',r).forEach(x=>x.classList.remove('bad'));say(fb,true,'<b>נכון.</b> '+r.dataset.w);upd();}
  else{o.classList.add('bad');say(fb,false,'<b>לא.</b> קראו שוב את השורה, ונסו אפשרות אחרת.');}}));});
 $('.rst',b).addEventListener('click',()=>{rows.forEach(r=>{r.classList.remove('solved');$$('.so',r).forEach(x=>x.classList.remove('ok','bad'));});b.classList.remove('solved');say(fb,null,'בחרו תשובה בכל שורה.');sc.textContent='0 / '+rows.length;});});

/* order: click the steps in the right order */
$$('.order').forEach(b=>{const pool=$('.opool',b),track=$('.otrack',b),fb=$('.fbbar',b),sc=$('.score',b);const chips=$$('.oc',pool);const n=chips.length;let k=0;const home=chips.slice();
 chips.forEach(c=>c.addEventListener('click',()=>{if(c.classList.contains('placed'))return;if(+c.dataset.i===k){c.classList.add('placed');c.classList.remove('bad');const li=document.createElement('li');li.innerHTML='<b>'+c.innerHTML+'</b><span>'+c.dataset.w+'</span>';track.appendChild(li);k++;sc.textContent=k+' / '+n;
   if(k===n){b.classList.add('solved');say(fb,true,'<b>הסדר נכון.</b> קראו את הנימוק שליד כל שלב.');}else say(fb,true,'<b>נכון.</b> '+c.dataset.w+' מה השלב הבא?');}
  else{c.classList.add('bad');setTimeout(()=>c.classList.remove('bad'),700);say(fb,false,'<b>עדיין לא.</b> '+b.dataset.hint);}}));
 $('.rst',b).addEventListener('click',()=>{k=0;track.innerHTML='';home.forEach(c=>c.classList.remove('placed','bad'));b.classList.remove('solved');sc.textContent='0 / '+n;say(fb,null,'לחצו על השלב שבא ראשון.');});});

/* pick: find every right item */
$$('.pick').forEach(b=>{const items=$$('.pk',b),fb=$('.fbbar',b),sc=$('.score',b);const nr=items.filter(x=>x.dataset.ok==='1').length;
 const upd=()=>{const d=items.filter(x=>x.classList.contains('ok')).length;sc.textContent=d+' / '+nr;if(d===nr){b.classList.add('solved');say(fb,true,'<b>מצאתם את כולם.</b> '+fb.innerHTML.replace(/^<b>נכון\.<\/b> /,''));}};
 items.forEach(x=>x.addEventListener('click',()=>{if(x.classList.contains('ok')||x.classList.contains('bad'))return;if(x.dataset.ok==='1'){x.classList.add('ok');say(fb,true,'<b>נכון.</b> '+x.dataset.w);upd();}else{x.classList.add('bad');say(fb,false,'<b>לא מתאים.</b> '+x.dataset.w);}}));
 $('.rst',b).addEventListener('click',()=>{items.forEach(x=>x.classList.remove('ok','bad'));b.classList.remove('solved');sc.textContent='0 / '+nr;say(fb,null,'לחצו על כל פריט שלדעתכם מתאים.');});});

/* compose: one option per row, the text is assembled, with a quality meter */
$$('.compose').forEach(b=>{const rows=$$('.crow',b),fb=$('.fbbar',b),sc=$('.score',b),out=$('.ctext',b),bar=$('.meter i',b),ml=$('.mlab',b);
 const upd=()=>{const ch=rows.map(r=>$('.co.on',r));const txt=ch.filter(Boolean).map(c=>c.textContent.trim()).join(' ');out.textContent=txt||'בחרו ניסוח בכל שורה, והטקסט ייבנה כאן.';
  const tot=ch.reduce((s,c)=>s+(c?+c.dataset.s:0),0),best=ch.filter(c=>c&&c.dataset.s==='2').length;const p=Math.round(tot/(rows.length*2)*100);bar.style.width=p+'%';bar.style.background=p<50?'#e5484d':p<100?'#e8960c':'#25a65f';
  ml.textContent=ch.some(Boolean)?('איכות: '+p+'%'+(p===100?' · ניסוח מלא':'')):'איכות: טרם נבחר';sc.textContent=best+' / '+rows.length;b.classList.toggle('solved',best===rows.length);return best===rows.length;};
 rows.forEach(r=>$$('.co',r).forEach(c=>c.addEventListener('click',()=>{$$('.co',r).forEach(x=>x.classList.remove('on','s0','s1','s2'));c.classList.add('on','s'+c.dataset.s);const all=upd();
  const s=+c.dataset.s;say(fb,s===2?true:s===1?'half':false,(s===2?'<b>ניסוח טוב.</b> ':s===1?'<b>חלקי.</b> ':'<b>חלש.</b> ')+c.dataset.w+(all?' <b>כל החלקים במיטבם.</b>':''));})));
 $('.rst',b).addEventListener('click',()=>{$$('.co',b).forEach(x=>x.classList.remove('on','s0','s1','s2'));upd();say(fb,null,'בחרו ניסוח אחד בכל שורה. אפשר להחליף בחירה.');});});

/* hands-on countdown */
$$('.tmr').forEach(t=>{const clock=t.parentElement.querySelector('.tclock');let left=0,h=null;const m=+t.dataset.m;const draw=()=>{const a=Math.floor(left/60),s=left%60;clock.textContent=String(a).padStart(2,'0')+':'+String(s).padStart(2,'0');clock.classList.toggle('end',left===0&&h===null&&t.dataset.ran==='1');};
 t.addEventListener('click',()=>{if(h){clearInterval(h);h=null;t.textContent='⏱ התחילו '+m+' דקות';left=m*60;t.dataset.ran='';draw();return;}left=m*60;t.dataset.ran='1';t.textContent='⏹ עצירה ואיפוס';draw();h=setInterval(()=>{left--;if(left<=0){left=0;clearInterval(h);h=null;t.textContent='⏱ התחילו '+m+' דקות';toast('הזמן הסתיים');}draw();},1000);});});

/* text checker: rule based feedback on a requirement, a user story or a prompt */
const VAGUE=['מהיר','מהירה','ידידותי','ידידותית','נוח','נוחה','יעיל','יעילה','קל','קלה','טוב','טובה','פשוט','פשוטה','מודרני','מודרנית','גמיש','גמישה','איכותי','איכותית','חכם','חכמה','מתקדם','מתקדמת','בהקדם','בערך','וכו'];
const has=(t,arr)=>arr.some(w=>t.includes(w));
const RULES={
 req:[['מי המשתמש','כתוב מי משתמש או מי אחראי',t=>has(t,['המשתמש','הלקוח','המלצר','המנהל','העובד','הנציג','המערכת','המזמין','השף','הטבח','המוקדן','הרכז','המתנדב','התורם','הסטודנט','המרצה','בעל ','בעלת ','מנהל','לקוח','עובד'])],
      ['מה הפעולה','יש פועל ברור: מה המערכת עושה',t=>has(t,['תציג','תשלח','תשמור','תחשב','תאפשר','תתריע','תעדכן','תרשום','תפיק','תבדוק','תסמן','יקבל','תקבל','יוכל','תוכל','יראה','תראה','מציג','שולח','שומר','מחשב','מאפשר','מתריע','מעדכן'])],
      ['מספר שאפשר למדוד','יש מספר: זמן, כמות או אחוז',t=>/\d/.test(t)],
      ['בלי מילים עמומות','אין מילים כמו מהיר, נוח, ידידותי',t=>!VAGUE.some(w=>new RegExp('(^|[\\s,.])'+w+'([\\s,.]|$)').test(t))],
      ['באיזה מצב','כתוב מתי או באיזה תנאי',t=>has(t,['כאשר','כש','אם ','בעת','לאחר','אחרי','לפני','בתוך','עד ','בכל '])]],
 story:[['בתור מי','פותח בתפקיד: בתור ...',t=>/(^|\s)(בתור|כ[א-ת]{3,})/.test(t)],
      ['מה רוצים','כתוב מה המשתמש רוצה לעשות',t=>has(t,['אני רוצה','ברצוני','אני צריך','אני צריכה','אני מבקש','אני מבקשת'])],
      ['בשביל מה','כתובה התועלת: כדי ש...',t=>has(t,['כדי ','על מנת','כך ש'])],
      ['תועלת, לא פתרון','לא נקוב כפתור, מסך או טכנולוגיה',t=>!has(t,['כפתור','מסך','טבלה','אפליקציה','SQL','דאטהבייס','בסיס נתונים','אקסל','Excel'])]],
 prompt:[['הקשר','מי אנחנו ומה המצב (הקשר)',t=>has(t,['אני ','אנחנו','הארגון','העסק','החברה','העמותה','המסעדה','אצלנו','רקע','הקשר'])&&t.length>60],
      ['משימה','פועל ברור: מה מבקשים שייעשה',t=>has(t,['כתוב','נסח','סכם','הצע','בנה','צור','השווה','בדוק','מיין','דרג','הפק','תכנן','זהה','פרט','הסבר'])],
      ['אילוצים','מה אסור, מה חובה, על מה להתבסס',t=>has(t,['אל ','בלי ','ללא ','רק ','לכל היותר','לא יותר','חובה','אסור','אם אינך','אם חסר','אל תמציא','התבסס'])],
      ['פורמט','איך התשובה צריכה להיראות',t=>has(t,['טבלה','רשימה','סעיפים','שורות','עמודות','פסקה','משפטים','נקודות','כותרת','בעברית','פורמט'])],
      ['בקשה לשאלות הבהרה','מזמינים את העוזר לשאול לפני שהוא עונה',t=>has(t,['שאל אותי','שאלות הבהרה','שאל שאלות','אם חסר'])]]};
$$('.checker').forEach(b=>{const R=RULES[b.dataset.kind],ta=$('.ckin',b),list=$('.cklist',b),bar=$('.meter i',b),ml=$('.mlab',b);
 list.innerHTML=R.map(r=>'<li><i>○</i><span><b>'+r[0]+'</b>'+r[1]+'</span></li>').join('');
 const run=()=>{const t=ta.value.trim();if(t.length<8){ml.textContent='כתבו לפחות משפט אחד, ואז לחצו על ״בדקו״';return -1;}let ok=0;$$('li',list).forEach((li,i)=>{const g=!!R[i][2](t);li.className=g?'g':'b';$('i',li).textContent=g?'✔':'✘';if(g)ok++;});
  const p=Math.round(ok/R.length*100);bar.style.width=p+'%';bar.style.background=p<50?'#e5484d':p<100?'#e8960c':'#25a65f';ml.textContent=ok===R.length?'כל הרכיבים נמצאו. עכשיו בדקו בעצמכם: האם התוכן נכון?':('נמצאו '+ok+' מתוך '+R.length+'. השלימו את מה שמסומן ב-✘ ובדקו שוב.');b.classList.toggle('solved',ok===R.length);return ok;};
 b.__run=run;$('.chk',b).addEventListener('click',run);$('.exb',b).addEventListener('click',e=>{ta.value=e.currentTarget.dataset.ex;run();});
 $('.rst',b).addEventListener('click',()=>{ta.value='';$$('li',list).forEach(li=>{li.className='';$('i',li).textContent='○';});bar.style.width='0';ml.textContent='כתבו ניסוח ולחצו על ״בדקו״';b.classList.remove('solved');});});


/* query visualiser: the tables react to the step that was just revealed. One table takes the effects of the walk;
   several tables (or a database tool, class multi) each carry their own. Effects: cols, rows, order, warn, set, cw, cg, show, showc, pc; hide, hidec. */
$$('.qviz').forEach(v=>{const steps=$$('.qstep',v);const own=v.classList.contains('multi');
 const T=$$('.qtab',v).map((q,qi)=>{const eff=JSON.parse((own?q.dataset.eff:(qi?'{}':v.dataset.eff))||'{}');const tds=$$('tbody td',q);tds.forEach(t=>t.dataset.o=t.innerHTML);return{q,eff,tb:$('tbody',q),rows:$$('tbody tr',q),tds};});
 const dbl=$$('.dbl',v);
 const syncT=(t,k)=>{const q=t.q,eff=t.eff,tb=t.tb,rows=t.rows;const hid=eff.hide||[],hidc=eff.hidec||[];const cell=(r,c)=>q.querySelector('tbody tr[data-r="'+r+'"] td[data-c="'+c+'"]');
  let cols=null,keep=null,order=null,warn=null,sets=[],cw=[],cg=[],shw=[],shc=[],pc=[];
  for(let i=1;i<=k;i++){const e=eff[i];if(!e)continue;if(e.cols)cols=e.cols;if(e.rows)keep=e.rows;if(e.order)order=e.order;warn=e.warn||null;cw=e.cw||[];if(e.cg)cg=e.cg;if(e.set)sets=sets.concat(e.set);if(e.show)shw=shw.concat(e.show);if(e.showc)shc=shc.concat(e.showc);if(e.pc)pc=pc.concat(e.pc);}
  t.tds.forEach(x=>{if(x.innerHTML!==x.dataset.o)x.innerHTML=x.dataset.o;x.classList.remove('cset','cwarn','cgood');});
  sets.forEach(s=>{const e=cell(s[0],s[1]);if(e){e.innerHTML=s[2];e.classList.add('cset');}});cw.forEach(s=>{const e=cell(s[0],s[1]);if(e)e.classList.add('cwarn');});cg.forEach(s=>{const e=cell(s[0],s[1]);if(e)e.classList.add('cgood');});
  rows.forEach(r=>r.classList.toggle('rhid',hid.includes(+r.dataset.r)&&!shw.includes(+r.dataset.r)));
  $$('[data-c]',q).forEach(c=>{const ci=+c.dataset.c;c.classList.toggle('chl',!!cols&&cols.includes(ci));c.classList.toggle('cdim',!!cols&&!cols.includes(ci));c.classList.toggle('chid',hidc.includes(ci)&&!shc.includes(ci));
   c.classList.remove('p1','p2','p3','p4');const pp=pc.filter(x=>x[0]===ci).pop();if(pp)c.classList.add(pp[1]);});
  rows.forEach(r=>{r.classList.toggle('rout',!!keep&&!keep.includes(+r.dataset.r));r.classList.toggle('rwarn',!!warn&&warn.includes(+r.dataset.r));});const want=(order||rows.map((_,i)=>i)).map(i=>rows[i]);if(want.some((r,i)=>tb.children[i]!==r))want.forEach(r=>tb.appendChild(r));};
 const sync=()=>{const k=steps.filter(s=>s.classList.contains('show')).length;T.forEach(t=>syncT(t,k));
  const bad=i=>T.some(t=>t.eff[i]&&(t.eff[i].warn||t.eff[i].cw)),good=i=>T.some(t=>t.eff[i]&&t.eff[i].cg);
  steps.forEach((st,i)=>{st.classList.toggle('qbad',bad(i+1)&&i===k-1);st.classList.toggle('qok',good(i+1)&&i===k-1);st.classList.toggle('qcur',i===k-1);});
  const cn=k?steps[k-1].dataset.n:'';dbl.forEach(l=>l.classList.toggle('cur',l.dataset.n===cn));};
 const code=$('.qcode',v),opt={attributes:true,subtree:true,attributeFilter:['class']};const mo=new MutationObserver(()=>{mo.disconnect();sync();mo.takeRecords();mo.observe(code,opt);});mo.observe(code,opt);sync();v.__sync=sync;});


/* static slides use the whole height: the body is enlarged until it fills the slide */
function fitSlides(){const k=()=>stage.getBoundingClientRect().width/1280||1;document.documentElement.classList.add('mvoff');
 slides.forEach(s=>{if(s.classList.contains('pd')||s.classList.contains('s1')||s.querySelector('.order,.checker,.memew,.mc,.qviz'))return;
  const grows=!!s.querySelector('.act:not(.sorter),.mc');const LIM=grows?612:664;
  const kids=[...s.children].filter(c=>!c.matches('.kick,h2,.ft,.toon,.crumb'));if(!kids.length)return;kids.forEach(c=>c.style.zoom='');
  const bottom=()=>{const sr=s.getBoundingClientRect();return Math.max(...kids.map(c=>c.getBoundingClientRect().bottom-sr.top))/k();};
  const top=(kids[0].getBoundingClientRect().top-s.getBoundingClientRect().top)/k();const room=LIM-top,h=bottom()-top;if(h<=0||h>room*0.95)return;
  const wide=()=>s.scrollWidth>s.clientWidth+1||[...s.querySelectorAll('.mock .mi')].some(m=>m.scrollWidth>m.clientWidth+1);let z=Math.min(1.7,room/h);for(let i=0;i<20&&z>1.03;i++){kids.forEach(c=>c.style.zoom=z);if(bottom()<=LIM&&!wide())break;z-=0.035;}
  if(z<=1.03||bottom()>LIM||wide())kids.forEach(c=>c.style.zoom='');});document.documentElement.classList.remove('mvoff');}
(document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(fitSlides);window.__fitSlides=fitSlides;


/* drag: complete a statement by dragging chips into blanks; hints grow with each miss */
$$('.drag').forEach(b=>{const slots=$$('.dslot',b),chips=$$('.dchip',b),fb=$('.fbbar',b),sc=$('.score',b),res=$('.dres',b);const cheer=(b.dataset.cheer||'').split('|');let nc=0,tries={},lvl={};
 const act=()=>slots.find(s=>s.classList.contains('act'));
 const setAct=s=>{slots.forEach(x=>x.classList.toggle('act',x===s));};
 const next=()=>slots.find(s=>!s.classList.contains('ok'));
 const left=()=>slots.filter(s=>!s.classList.contains('ok')).length;
 const done=()=>{sc.textContent=(slots.length-left())+' / '+slots.length;if(!left()){b.classList.add('solved');res.classList.add('on');say(fb,true,'<b>🎉 כל הכבוד, הפקודה שלמה.</b>'+(res.textContent.trim()?' ראו מה המסד עשה איתה.':''));}};
 const place=(s,c,given)=>{s.classList.add('ok');s.classList.toggle('given',!!given);s.innerHTML='<b>'+c.innerHTML+'</b>';c.classList.add('used');setAct(next());
  if(left())say(fb,true,(given?'<b>הנה התשובה.</b> ':'<b>'+cheer[nc++%cheer.length]+'</b> ')+s.dataset.w+' <span class="dcnt">נשארו '+left()+'.</span>');done();};
 const flash=(e)=>{e.classList.add('bad');setTimeout(()=>e.classList.toggle('bad',false),600);};
 const tryPut=(s,c)=>{if(!s||!c||s.classList.contains('ok')||c.classList.contains('used'))return;const k=s.dataset.k;
  if(c.dataset.v===s.dataset.a){place(s,c,false);return;}
  tries[k]=(tries[k]||0)+1;flash(s);flash(c);
  const t=tries[k];say(fb,false,t===1?'<b>עדיין לא, וזה בסדר.</b> '+s.dataset.h1:t===2?'<b>עוד רמז:</b> '+s.dataset.h2:'<b>כמעט.</b> '+s.dataset.h2+' אפשר גם ללחוץ ״השלימו לי״.');};
 chips.forEach(c=>{c.addEventListener('click',()=>tryPut(act()||next(),c));
  c.addEventListener('dragstart',e=>{e.dataTransfer.setData('text/plain',c.dataset.v);b.__drag=c;c.classList.add('lift');});
  c.addEventListener('dragend',()=>c.classList.toggle('lift',false));});
 slots.forEach(s=>{s.addEventListener('click',()=>{if(!s.classList.contains('ok')){setAct(s);say(fb,null,'משבצת '+(+s.dataset.k+1)+' נבחרה. גררו אליה קובייה, או לחצו על קובייה.');}});
  s.addEventListener('dragover',e=>{e.preventDefault();s.classList.add('over');});
  s.addEventListener('dragleave',()=>s.classList.toggle('over',false));
  s.addEventListener('drop',e=>{e.preventDefault();s.classList.toggle('over',false);if(!s.classList.contains('ok'))setAct(s);tryPut(s,b.__drag);});});
 $('.dhint',b).addEventListener('click',()=>{const s=act()||next();if(!s)return;const k=s.dataset.k;lvl[k]=(lvl[k]||0)+1;say(fb,'half',lvl[k]===1?'<b>💡 רמז:</b> '+s.dataset.h1:'<b>💡 רמז נוסף:</b> '+s.dataset.h2);});
 $('.dgive',b).addEventListener('click',()=>{const s=act()||next();if(!s)return;const c=chips.find(c=>!c.classList.contains('used')&&c.dataset.v===s.dataset.a);if(c)place(s,c,true);});
 $('.rst',b).addEventListener('click',()=>{slots.forEach((s,i)=>{['ok','given','bad'].forEach(x=>s.classList.toggle(x,false));s.innerHTML='<i>'+(i+1)+'</i>';});chips.forEach(c=>{c.classList.toggle('used',false);});tries={};lvl={};nc=0;setAct(slots[0]);b.classList.toggle('solved',false);res.classList.toggle('on',false);sc.textContent='0 / '+slots.length;say(fb,null,'גררו קובייה אל משבצת 1, או לחצו על קובייה.');});});

/* environment: the SQL lab opens over the slide, on one short activation (meeting 4 on) */
(function(){const bs=$$('.envgo');if(!bs.length)return;let ov=null;
 const close=()=>{if(!ov)return;ov.remove();ov=null;document.body.classList.remove('envon');};
 const open=src=>{close();ov=document.createElement('div');ov.id='envov';
  ov.innerHTML='<div class="envbar"><b>🧪 סביבת העבודה: מסד SQLite אמיתי, עם השבוע של הביסטרו</b><span>Esc סוגר</span><button class="abtn envx">✕ חזרה למצגת</button></div><iframe src="'+src+'" title="סביבת העבודה"></iframe>';
  document.body.appendChild(ov);document.body.classList.add('envon');
  ov.querySelector('.envx').addEventListener('click',close);ov.addEventListener('click',e=>e.stopPropagation());
  setTimeout(()=>{const f=ov&&ov.querySelector('iframe');if(f)f.focus();},400);};
 bs.forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();open(b.dataset.src);}));
 addEventListener('keydown',e=>{if(!ov)return;if(e.key==='Escape')close();e.stopImmediatePropagation();},true);
 addEventListener('message',e=>{if(e.data&&e.data.envClose)close();});
 window.__env={open,close,isOpen:()=>!!ov};})();


/* kinetic stage (meeting 5 on): every card takes the state of the number of steps revealed so far; lines and captions show between two steps */
$$('.kviz').forEach(v=>{const code=$('.qcode',v),steps=$$('.qstep',v),cards=$$('.kc',v),marks=$$('[data-ks]',v);
 const S=cards.map(c=>JSON.parse(c.dataset.s));cards.forEach((c,i)=>{c.__k=(S[i][0]&&S[i][0][2])||'';});
 const sync=()=>{const k=steps.filter(s=>s.classList.contains('show')).length;let q=0;
  cards.forEach((c,i)=>{const a=S[i][Math.min(k,S[i].length-1)];const key=JSON.stringify(a);if(c.__p!==undefined&&c.__p!==key){c.style.setProperty('--kd',Math.min(q*60,600)+'ms');q++;}else c.style.setProperty('--kd','0ms');c.__p=key;
   if(c.__k)c.__k.split(' ').filter(Boolean).forEach(x=>c.classList.remove(x));
   if(!a){c.classList.add('kh');c.__k='';return;}
   c.classList.remove('kh');c.style.transform='translate('+a[0]+'px,'+a[1]+'px) rotate('+(a[3]||0)+'deg)';c.__k=a[2]||'';
   c.__k.split(' ').filter(Boolean).forEach(x=>c.classList.add(x));});
  marks.forEach(m=>{const r=m.dataset.ks.split(',').map(Number);m.classList.toggle('kon',k>=r[0]&&k<r[1]);});};
 const opt={attributes:true,subtree:true,attributeFilter:['class']};const mo=new MutationObserver(()=>{mo.disconnect();sync();mo.takeRecords();mo.observe(code,opt);});mo.observe(code,opt);sync();v.__ksync=sync;});

/* motion layer (meeting 5 on): a small celebration on a right answer, numbers that count up, the route on part openers */
(function(){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,ALL=/[?&]all/.test(location.search);
 const COL=['#ff6a4d','#f0b429','#25a65f','#2f6fd6','#6d4df2','#d6336c','#0f9d90'];let entered=performance.now();
 function burst(el,n){if(RM||ALL||!el||performance.now()-entered<300)return;const r=el.getBoundingClientRect();if(!r.width)return;
  const L=document.createElement('div');L.className='mvfx';document.body.appendChild(L);const x0=r.left+r.width/2,y0=r.top+Math.min(r.height/2,40);
  for(let i=0;i<(n||28);i++){const p=document.createElement('i'),z=6+Math.random()*7;
   p.style.cssText='left:'+x0+'px;top:'+y0+'px;width:'+z+'px;height:'+(Math.random()<.5?z:z*1.8)+'px;background:'+COL[i%COL.length]+';border-radius:'+(Math.random()<.35?'50%':'2px');L.appendChild(p);
   const a=(-90+(Math.random()*150-75))*Math.PI/180,v=130+Math.random()*200,dx=Math.cos(a)*v,dy=Math.sin(a)*v,rot=Math.random()*720-360;
   p.animate([{transform:'translate(-50%,-50%)',opacity:1},{transform:'translate(calc(-50% + '+dx*.75+'px),calc(-50% + '+dy*.75+'px)) rotate('+rot*.6+'deg)',opacity:1,offset:.55},
    {transform:'translate(calc(-50% + '+dx+'px),calc(-50% + '+(dy+160)+'px)) rotate('+rot+'deg)',opacity:0}],{duration:1100+Math.random()*500,easing:'cubic-bezier(.2,.7,.4,1)',fill:'forwards'});}
  setTimeout(()=>L.remove(),1900);}
 window.__burst=burst;
 /* numbers on the tablet count up from zero, and end on exactly the text they had */
 function countUp(root){if(RM)return;$$('.tki b .n,.vb em,.hb b',root).forEach(e=>{if(e.children.length)return;if(e.dataset.o===undefined)e.dataset.o=e.textContent;const o=e.dataset.o;
  const m=o.match(/^(\D*?)([\d,]*\d(?:\.\d+)?)(\D*)$/);if(!m)return;const v=parseFloat(m[2].replace(/,/g,'')),dec=(m[2].split('.')[1]||'').length,com=m[2].includes(',');if(!v){e.textContent=o;return;}
  const t0=performance.now()+250,D=900;cancelAnimationFrame(e.__raf);
  const f=t=>{const x=Math.min(1,Math.max(0,(t-t0)/D)),y=1-Math.pow(1-x,3),w=v*y;let s=dec?w.toFixed(dec):String(Math.round(w));if(com)s=Number(s).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec});
   e.textContent=x>=1?o:m[1]+s+m[3];if(x<1)e.__raf=requestAnimationFrame(f);};e.textContent=m[1]+(dec?(0).toFixed(dec):'0')+m[3];e.__raf=requestAnimationFrame(f);});}
 /* the route of the day on every part opener: parts done, this part, parts ahead */
 const cr=$('.slide .crumb');const parts=cr?[...cr.children].map(x=>x.textContent):[];
 if(parts.length)$$('.slide.pd').forEach(s=>{const n=+(($('.pd-num',s)||{}).textContent||0),pin=$('.pd-in',s);if(!n||!pin)return;const t=document.createElement('div');t.className='pdtrack';t.setAttribute('aria-hidden','true');
  t.innerHTML=parts.map((p,j)=>'<div class="pts'+(j+1<n?' done':j+1===n?' now':'')+'" style="--i:'+j+'"><i>'+(j+1<n?'✓':j+1)+'</i><span>'+p+'</span></div>').join('');pin.insertBefore(t,pin.firstChild);});
 $$('.flips').forEach(f=>$$('.fl',f).forEach((x,i)=>x.style.setProperty('--fi',i)));
 /* one watcher: a slide comes on, a vote is revealed, an activity is solved, a multiple choice is right */
 const mo=new MutationObserver(rs=>{rs.forEach(r=>{const t=r.target,was=' '+(r.oldValue||'')+' ',c=t.classList,got=k=>c.contains(k)&&!was.includes(' '+k+' ');
  if(c.contains('slide')&&got('on')){entered=performance.now();countUp(t);}
  else if(c.contains('tch')&&got('show'))countUp(t);
  else if(c.contains('pv')&&got('show')){const o=t.closest('.pred')&&$('.po.ok',t.closest('.pred'));setTimeout(()=>burst(o,30),180);}
  else if(c.contains('act')&&got('solved'))burst($('.fbbar',t)||t,$('.given',t)?12:30);
  else if(c.contains('mc')&&got('done'))setTimeout(()=>{if(!$('.o.bad',t))burst($('.o.ok',t),22);},0);});});
 mo.observe(stage,{attributes:true,subtree:true,attributeFilter:['class'],attributeOldValue:true});
 const on=$('.slide.on');if(on)countUp(on);})();
/* meeting 6: the budget game. Pick requests into 15 working days; the four that make the evening must be in, with slack left. */
(function(){document.querySelectorAll('.budget').forEach(function(g){
 var cap=+g.dataset.cap,items=[].slice.call(g.querySelectorAll('.bgi')),n=g.querySelector('.bgn b'),bar=g.querySelector('.bgbar i'),msg=g.querySelector('.bgmsg'),why=g.querySelector('.bgwhy'),won=false;
 function upd(last){var on=items.filter(function(b){return b.getAttribute('aria-pressed')==='true'}),sum=on.reduce(function(s,b){return s+ +b.dataset.d},0);
  var miss=items.filter(function(b){return b.dataset.b==='m'&&on.indexOf(b)<0}),extra=on.filter(function(b){return b.dataset.b!=='m'});
  n.textContent=sum;bar.style.width=Math.min(100,sum/cap*100)+'%';bar.style.background=sum>cap?'#e0454f':sum>12?'#e8960c':'#2f6fd6';
  var t='לחצו על מה שנכנס לגרסה הראשונה.',c='';
  if(sum>cap){t='לא נכנס: חסרים '+(sum-cap)+' ימים. מה יוצא?';c='bad';}
  else if(on.length&&miss.length){t='בערב עדיין חסר: '+miss.map(function(b){return b.querySelector('b').textContent}).join(', ')+'.';c='warn';}
  else if(on.length&&sum>12){t='נכנס, אבל נשארו '+(cap-sum)+' ימי מרווח. מה קורה אם משהו נתקע?';c='warn';}
  else if(on.length&&!extra.length){t='ערב שעובד, ושלושה ימי מרווח.';c='ok';}
  msg.textContent=t;msg.className='bgmsg '+c;why.textContent=last?last.querySelector('b').textContent+': '+last.dataset.why:'';
  if(c==='ok'&&!won&&window.__burst)window.__burst(msg,30);won=c==='ok';}
 items.forEach(function(b){b.addEventListener('click',function(){b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')==='true'?'false':'true');upd(b);});});
 g.querySelector('.bgr').addEventListener('click',function(){items.forEach(function(b){b.setAttribute('aria-pressed','false')});upd();});});})();
/* meeting 6: the delay game. A click adds a day to a task; start days, the trial, the end and the critical chain are computed again. */
(function(){document.querySelectorAll('.delay').forEach(function(g){
 var cap=+g.dataset.cap,R=[].slice.call(g.querySelectorAll('.dgr')),A={},won={};R.forEach(function(r){A[r.dataset.k]={r:r,b:+r.dataset.d,d:+r.dataset.d,p:r.dataset.p?r.dataset.p.split(' '):[]};});
 function calc(){var ks=Object.keys(A);ks.forEach(function(k){var a=A[k];a.s=a.p.reduce(function(m,x){return Math.max(m,A[x].e)},0);a.e=a.s+a.d;a.c=false;});
  var end=Math.max.apply(null,ks.map(function(k){return A[k].e}));(function mark(k){A[k].c=true;A[k].p.forEach(function(x){if(A[x].e===A[k].s)mark(x)});})('F');
  ks.forEach(function(k){var a=A[k],i=a.r.querySelector('.dgt i');i.style.right=(a.s/18*100)+'%';i.style.width=(a.d/18*100)+'%';i.classList.toggle('cr',a.c);i.textContent=a.d>a.b?'+'+(a.d-a.b):'';});
  var tr=A.T.s+1,buf=cap-end,o={trial:'יום '+tr,end:'יום '+end,buf:buf<0?'חסרים '+(-buf):buf};
  g.querySelectorAll('.dgn').forEach(function(x){x.firstChild.textContent=o[x.dataset.o];x.classList.toggle('bad',x.dataset.o==='buf'&&buf<0||x.dataset.o==='trial'&&tr>10);});
  var add=ks.filter(function(k){return A[k].d>A[k].b});
  if(tr===11)hit('a');if(tr===10&&add.some(function(k){return A[k].d-A[k].b>=2}))hit('b');if(A.N1.c&&!A.R4.c)hit('c');}
 function hit(q){if(won[q])return;won[q]=1;var li=g.querySelector('[data-q="'+q+'"]');li.classList.add('ok');if(window.__burst)window.__burst(li,18);}
 R.forEach(function(r){r.querySelector('.dgb').addEventListener('click',function(){var a=A[r.dataset.k];if(calcEnd()>=18)return;a.d++;calc();});});
 function calcEnd(){return A.F.e;}
 g.querySelector('.bgr').addEventListener('click',function(){Object.keys(A).forEach(function(k){A[k].d=A[k].b});calc();});calc();});})();

/* meeting 6: the pencil, in the body of the slide (Shay, 28.12.2026). Whatever is written by hand is written by a pencil, stroke after stroke, together with the ordinary click:
   handwriting and cartoons in the layout (svg.pn), and marks on what is already there (data-ink: highlighter, ring, underline, cross, box, arrow, note).
   A click while it writes finishes the writing. */
(function(){if(!$('.pn,[data-ink]'))return;const NS='http://www.w3.org/2000/svg';
 const SP={norm:1,slow:.55,fast:2,off:0},NM={norm:'רגיל',slow:'איטי',fast:'מהיר',off:'מיידי'},ORD=['norm','slow','fast','off'];let mode='norm';try{const m=localStorage.getItem('tc-pen');if(m in SP)mode=m;}catch(e){}
 if(/[?&](still|all)\b/.test(location.search))mode='off';
 const el=(n,a)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);return e;};
 const P=document.createElement('div');P.id='pencil';P.className='noprint';P.setAttribute('aria-hidden','true');
 P.innerHTML='<svg viewBox="0 0 130 130" width="130" height="130"><g transform="translate(2 2) rotate(42)"><path d="M0 0L17 -6.8L17 6.8Z" fill="#f3d9b1"/><path class="ik" d="M0 0L7 -2.8L7 2.8Z"/><path class="ik" d="M17 -6.8Q14.5 -4.5 17 -2.3Q14.5 0 17 2.3Q14.5 4.5 17 6.8L104 6.8L104 -6.8Z"/><rect x="17" y="-4.6" width="87" height="3" fill="#fff" opacity=".4"/><rect x="17" y="2.6" width="87" height="4.2" fill="#000" opacity=".16"/><rect x="104" y="-6.8" width="8" height="13.6" fill="#c3cad6"/><rect x="112" y="-6.8" width="13" height="13.6" rx="4.5" fill="#ef8f9c"/></g></svg>';
 document.body.appendChild(P);
 const Z=()=>stage.getBoundingClientRect().width/1280||1;let Q=[],raf=0,last=0,hold=0,px=null,py=null,hid=0,ink='';
 const now=()=>slides[cur];
 function put(x,y,up,c){clearTimeout(hid);if(c!==ink){ink=c;$$('.ik',P).forEach(e=>e.setAttribute('fill',c));}P.style.opacity=1;px=x;py=y;P.style.transform='translate('+x.toFixed(1)+'px,'+(y-up).toFixed(1)+'px) scale('+Z().toFixed(3)+')';}
 const rest=()=>{clearTimeout(hid);hid=setTimeout(()=>{P.style.opacity=0;px=null;},480);};
 /* ---- the point of the pencil on a stroke, in pixels of the screen ---- */
 function where(o,l){const s=o.svg,b=o.box||(o.box=s.getBoundingClientRect()),v=s.viewBox.baseVal;if(!o.m){let g=s.__o;if(!g){g=el('g',{});s.appendChild(g);s.__o=g;}const a=g.getCTM(),m=o.e.getCTM();if(!a||!m)return null;o.m=a.inverse().multiply(m);}
  const p=(o.pe||o.e).getPointAtLength(l),m=o.m,x=m.a*p.x+m.c*p.y+m.e,y=m.b*p.x+m.d*p.y+m.f;return[b.left+(x-v.x)*b.width/v.width,b.top+(y-v.y)*b.height/v.height];}
 const isF=e=>e.tagName==='text'||e.classList.contains('f')&&e.getAttribute('fill')!=='none';
 function prime(e){e.style.opacity=0;if(isF(e))return;const L=e.getTotalLength();e.style.strokeDasharray=L+' '+(L+9);e.style.strokeDashoffset=L;}
 function done(e){if(e.__m){e.removeAttribute('mask');e.__m.replaceWith();e.__m=null;}e.style.opacity='';e.style.strokeDasharray='';e.style.strokeDashoffset='';}
 /* the outline first, then its colour */
 const key=e=>e.tagName+['d','cx','cy','rx','ry','r','x','y','width','height'].map(a=>e.getAttribute(a)).join('|');
 const kids=s=>{const a=$$('.s,.f',s);for(let i=0;i<a.length-1;i++)if(isF(a[i])&&a[i].tagName!=='text'&&!isF(a[i+1])&&key(a[i])===key(a[i+1])){const t=a[i];a[i]=a[i+1];a[i+1]=t;i++;}return a;};
 /* colouring: the fill appears under a zigzag of the pencil; a sentence appears from right to left */
 let mid=0;
 function scrib(o){const e=o.e,b=e.getBBox(),T=e.tagName==='text';let d,w;if(T){w=b.height*1.5;const y=b.y+b.height/2;d='M'+(b.x+b.width+4)+' '+y+'L'+(b.x-4)+' '+y;}
  else{const v=b.height>b.width*1.5,A=v?b.width:b.height,B=v?b.height:b.width,n=Math.max(2,Math.min(9,Math.ceil(A/17)));w=A/n*1.75+2;d='';for(let i=0;i<=n;i++){const a=(v?b.x+b.width:b.y)+(v?-1:1)*A*i/n,q=(v?b.y:b.x)+(i%2?0:B),q2=(v?b.y:b.x)+(i%2?B:0);d+=v?(i?'L':'M')+a+' '+q2+'L'+a+' '+q:(i?'L':'M')+q+' '+a+'L'+q2+' '+a;}}
  const m=el('mask',{id:'pq'+(++mid),maskUnits:'userSpaceOnUse',x:b.x-w,y:b.y-w,width:b.width+2*w,height:b.height+2*w}),p=el('path',{d,stroke:'#fff','stroke-width':w,fill:'none','stroke-linejoin':'round'});m.appendChild(p);o.svg.appendChild(m);o.pe=p;o.L=p.getTotalLength();p.style.strokeDasharray=o.L+' '+(o.L+w*2);p.style.strokeDashoffset=o.L;e.__m=m;e.setAttribute('mask','url(#pq'+mid+')');}
 function strokesOf(svg,list,cap){const out=[];let sum=0;list.forEach(e=>{if(isF(e)){const T=e.tagName==='text',b=e.getBBox(),A=Math.sqrt(b.width*b.height),w=T?Math.max(180,Math.min(620,e.textContent.length*42)):A<13?60:Math.max(110,Math.min(560,60+A*3.1)),c=e.getAttribute('fill')||'#1b2d55';out.push({f:A<13&&!T,z:1,e,svg,ms:w,c:/^#f[a-f0-9]?f|^#fff/i.test(c)?'#b9c4da':c});sum+=w;return;}
   const L=e.getTotalLength(),t=/scale\(([\d.]+)/.exec(e.getAttribute('transform')||''),k=t?+t[1]:1,vb=svg.viewBox.baseVal,zz=svg.clientWidth&&vb.width?svg.clientWidth/vb.width:1,n=L*k*zz,ms=Math.max(e.classList.contains('hl')?52:70,n/(e.classList.contains('hl')?.42:.62));out.push({e,L,svg,ms,c:e.getAttribute('stroke')||'#1b2d55',mk:e.classList.contains('pmk')});sum+=ms+16;});
  if(cap&&sum>cap)out.forEach(o=>{o.ms*=cap/sum;o.v=cap/sum;});return out;}
 /* ---- where is the target of a mark? in units of the slide ---- */
 function rectsOf(s,T){const sb=s.getBoundingClientRect(),k=sb.width/1280,F=r=>({x:(r.left-sb.left)/k,y:(r.top-sb.top)/k,w:r.width/k,h:r.height/k});let m=/^"(.*)"(?:#(\d+))?$/.exec(T);
  if(m){let c=+(m[2]||1),n;const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);while(n=w.nextNode()){const pe=n.parentElement;if(pe.closest('.ft,.crumb,.more-c,script'))continue;let i=-1;while((i=n.nodeValue.indexOf(m[1],i+1))>=0){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+m[1].length);const R=[...r.getClientRects()].filter(q=>q.width>1);if(!R.length)continue;if(--c===0)return R.map(F);}}
   /* a phrase that runs across a number or a bold word: search the joined text, one frame a line */
   const L=[];let J='';const w2=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);while(n=w2.nextNode()){if(n.parentElement.closest('.ft,.crumb,.more-c,script'))continue;L.push([n,J.length]);J+=n.nodeValue.replace(/\u00a0/g,' ');}
   let j=-1;c=+(m[2]||1);const at=p=>{let q=L[0];for(const l of L){if(l[1]<=p)q=l;else break;}return[q[0],p-q[1]];};
   while((j=J.indexOf(m[1],j+1))>=0){const r=document.createRange(),a=at(j),z=at(j+m[1].length-1);r.setStart(a[0],a[1]);r.setEnd(z[0],z[1]+1);const R=[...r.getClientRects()].filter(q=>q.width>1).map(F);if(!R.length||--c)continue;
    const G=[];R.forEach(q=>{const g=G.find(o=>Math.abs(o.y+o.h/2-q.y-q.h/2)<Math.max(o.h,q.h)/2);if(g){const X=Math.max(g.x+g.w,q.x+q.w),Y=Math.max(g.y+g.h,q.y+q.h);g.x=Math.min(g.x,q.x);g.y=Math.min(g.y,q.y);g.w=X-g.x;g.h=Y-g.y;}else G.push({...q});});return G;}
   return[];}
  m=/^(?:t(\d+))?r(\d+)(?:c(\d+))?$/.exec(T);let e;if(m){const t=$$('table',s)[(+m[1]||1)-1],r=t&&t.rows[+m[2]];e=r&&(m[3]?r.cells[m[3]-1]:r);}else e=$(T,s);if(!e)return[];const r=e.getBoundingClientRect();return r.width?[F(r)]:[];}
 const uni=R=>{const x=Math.min(...R.map(r=>r.x)),y=Math.min(...R.map(r=>r.y));return{x,y,w:Math.max(...R.map(r=>r.x+r.w))-x,h:Math.max(...R.map(r=>r.y+r.h))-y};};
 let seed=5;const wb=a=>{seed=(seed*16807)%2147483647;return(seed/2147483647-.5)*a;},f1=v=>v.toFixed(1);
 function layer(s,m){const c=m?'inkl m':'inkl';let g=$('svg.'+c.replace(' ','.')+(m?'':':not(.m)'),s);if(!g){g=el('svg',{class:c,viewBox:'0 0 1280 720','stroke-linecap':'round','stroke-linejoin':'round'});s.appendChild(g);}return g;}
 function mark(host,c){const s=host.closest('.slide'),out=[],add=(d,col,w,o)=>{const sv=layer(s,o&&o.mk),e=el('path',Object.assign({class:'s'+(o&&o.mk?' pmk':'')+(o&&o.hl?' hl':''),d,stroke:col,'stroke-width':w,fill:'none'},o&&o.tf?{transform:o.tf}:{},o&&o.mk?{'stroke-linecap':'butt'}:{}));sv.appendChild(e);(host.__ink=host.__ink||[]).push(e);out.push([sv,e]);};
  let k=c[0];const miss=t=>{console.warn('pencil: no target',s.id,JSON.stringify(t));(window.__penmiss=window.__penmiss||[]).push(s.id+' '+t);return[];};
  const pen=(P0,x,y,col)=>P0.forEach(q=>add(q[0],col,q[2],{tf:'translate('+f1(x)+' '+f1(y)+') '+q[1],hl:1}));
  if(k==='at'){pen(c[6],c[1]-c[3],c[2]-c[4]/2,c[5]);return out;}
  const R=rectsOf(s,c[1]);if(!R.length)return miss(c[1]);let b=uni(R);
  if(c[0]==='ring'&&b.w>130){k='box';if(/^(t\d)?r\d+c\d+$/.test(c[1]))b={x:b.x+12,y:b.y+9,w:b.w-24,h:b.h-18};}   /* a wide ring cuts the end letters: draw a frame */
  if(k==='hl')R.forEach(r=>{const h=r.h*(r.h>44?.86:.8);add('M'+f1(r.x+r.w+4)+' '+f1(r.y+r.h*.52+wb(2))+'L'+f1(r.x-4)+' '+f1(r.y+r.h*.52+wb(2)),c[2],h,{mk:1});});
  if(k==='ring'){const x=b.x+b.w/2,y=b.y+b.h/2,rx=b.w/2*1.14+(b.w<70?6:11),ry=b.h/2+(b.h>44?4:7),q=n=>n+wb(4);add(`M${f1(x-rx*.35)} ${f1(y-ry*1.03)}C${f1(q(x-rx*1.1))} ${f1(y-ry*.95)} ${f1(q(x-rx*1.12))} ${f1(q(y+ry))} ${f1(x-rx*.05)} ${f1(y+ry)}C${f1(q(x+rx*1.15))} ${f1(y+ry)} ${f1(q(x+rx*1.14))} ${f1(y-ry*.98)} ${f1(x-rx*.1)} ${f1(y-ry*1.1)}C${f1(x-rx*.5)} ${f1(y-ry*1.14)} ${f1(x-rx*.75)} ${f1(y-ry*.92)} ${f1(x-rx*.86)} ${f1(y-ry*.66)}`,c[2],3.6);}
  if(k==='und')R.forEach(r=>{const y=r.y+r.h+1;add(`M${f1(r.x+r.w+3)} ${f1(y+wb(2))}Q${f1(r.x+r.w/2)} ${f1(y+4+wb(3))} ${f1(r.x-3)} ${f1(y+wb(2))}`,c[2],3.6);});
  if(k==='x'&&(b.h<45||(b.h<64&&b.w>120&&!/^(t\d)?r\d+c\d+$/.test(c[1])))){add(`M${f1(b.x+b.w+5)} ${f1(b.y+b.h*.5+wb(2))}Q${f1(b.x+b.w/2)} ${f1(b.y+b.h*.5+wb(4))} ${f1(b.x-5)} ${f1(b.y+b.h*.56)}`,c[2],3.8);}
  else if(k==='x'){const a=Math.min(8,b.h*.1);add(`M${f1(b.x+b.w-2)} ${f1(b.y+a)}Q${f1(b.x+b.w/2+wb(9))} ${f1(b.y+b.h/2+wb(5))} ${f1(b.x+2)} ${f1(b.y+b.h-a)}`,c[2],4.2);add(`M${f1(b.x+2)} ${f1(b.y+a)}Q${f1(b.x+b.w/2+wb(9))} ${f1(b.y+b.h/2+wb(5))} ${f1(b.x+b.w-2)} ${f1(b.y+b.h-a)}`,c[2],4.2);}
  if(k==='box'){const x=b.x-7,y=b.y-5,X=b.x+b.w+7,Y=b.y+b.h+5;add(`M${f1(X-6)} ${f1(y+wb(2))}L${f1(x+4)} ${f1(y+wb(3))}Q${f1(x)} ${f1(y)} ${f1(x)} ${f1(y+6)}L${f1(x+wb(3))} ${f1(Y-5)}Q${f1(x)} ${f1(Y)} ${f1(x+6)} ${f1(Y)}L${f1(X-5)} ${f1(Y+wb(3))}Q${f1(X)} ${f1(Y)} ${f1(X)} ${f1(Y-6)}L${f1(X+wb(3))} ${f1(y-3)}`,c[2],3.6);}
  if(k==='tick'){const h=Math.min(40,Math.max(24,b.h*.8)),x=b.x-h*1.15,y=b.y+b.h/2;add(`M${f1(x)} ${f1(y+h*.1)}L${f1(x+h*.33)} ${f1(y+h*.46)}L${f1(x+h*.95)} ${f1(y-h*.55)}`,c[2],5);}
  if(k==='brace'){const B=uni(rectsOf(s,c[2]).concat(R)),r=c[3]==='r',x=r?B.x+B.w+8:B.x-8,d=r?14:-14,y0=B.y+2,y1=B.y+B.h-2,ym=(y0+y1)/2;add(`M${f1(x)} ${f1(y0)}Q${f1(x+d)} ${f1(y0)} ${f1(x+d)} ${f1(y0+12)}L${f1(x+d)} ${f1(ym-10)}Q${f1(x+d)} ${f1(ym)} ${f1(x+d*1.9)} ${f1(ym)}Q${f1(x+d)} ${f1(ym)} ${f1(x+d)} ${f1(ym+10)}L${f1(x+d)} ${f1(y1-12)}Q${f1(x+d)} ${f1(y1)} ${f1(x)} ${f1(y1)}`,c[4],3.6);}
  if(k==='note'){const w=c[3],h=c[4],S=c[2],g=12;let x,y;if(S==='left'){x=b.x-w-g-6;y=b.y+b.h/2-h/2;}else if(S==='right'){x=b.x+b.w+g+6;y=b.y+b.h/2-h/2;}else{x=b.x+b.w/2-w/2;y=S==='above'?b.y-h-g:b.y+b.h+g;}x=Math.max(14,Math.min(1266-w,x));y=Math.max(8,Math.min(700-h,y));pen(c[6],x,y,c[5]);}
  if(k==='hop'){const R2=rectsOf(s,c[2]);if(!R2.length)return miss(c[2]);const d=uni(R2),x1=b.x+b.w+20,y1=b.y+b.h/2,x2=d.x+d.w+12,y2=d.y+d.h/2,X=Math.max(x1,x2)+74;add(`M${f1(x1)} ${f1(y1)}C${f1(X)} ${f1(y1)} ${f1(X)} ${f1(y2)} ${f1(x2)} ${f1(y2)}`,c[3],4.4);add(`M${f1(x2)} ${f1(y2)}L${f1(x2+17)} ${f1(y2-9)}`,c[3],4.4);add(`M${f1(x2)} ${f1(y2)}L${f1(x2+17)} ${f1(y2+9)}`,c[3],4.4);}
  if(k==='arr'){const R2=rectsOf(s,c[2]);if(!R2.length)return miss(c[2]);const d=uni(R2),cx=b.x+b.w/2,cy=b.y+b.h/2,dx=d.x+d.w/2,dy=d.y+d.h/2,edge=(r,x,y,tx,ty)=>{const ux=tx-x,uy=ty-y,k=Math.min(ux?(r.w/2+9)/Math.abs(ux):9,uy?(r.h/2+7)/Math.abs(uy):9,.8);return[x+ux*k,y+uy*k];};
   const[x1,y1]=edge(b,cx,cy,dx,dy),[x2,y2]=edge(d,dx,dy,cx,cy),mx=(x1+x2)/2-(y2-y1)*c[4],my=(y1+y2)/2+(x2-x1)*c[4],an=Math.atan2(y2-my,x2-mx),L=15,t=q=>'L'+f1(x2-L*Math.cos(an+q))+' '+f1(y2-L*Math.sin(an+q));
   add(`M${f1(x1)} ${f1(y1)}Q${f1(mx)} ${f1(my)} ${f1(x2)} ${f1(y2)}`,c[3],4);add(`M${f1(x2)} ${f1(y2)}`+t(.5),c[3],4);add(`M${f1(x2)} ${f1(y2)}`+t(-.5),c[3],4);}
  return out;}
 /* ---- jobs: a drawing in the layout, or one mark. A mark is measured only when its turn comes ---- */
 const jobs=a=>{const J=[];a.forEach(h=>{if(h.matches('svg.pn'))J.push({svg:h,wait:0});else JSON.parse(h.dataset.ink).forEach(c=>J.push({host:h,c}));});return J;};
 function open(j){if(j.svg)return strokesOf(j.svg,kids(j.svg),j.svg.classList.contains('hnd')?2600:8200);const m=mark(j.host,j.c);m.forEach(x=>prime(x[1]));const out=[];m.forEach(x=>out.push(...strokesOf(x[0],[x[1]])));const sum=out.reduce((a,o)=>a+o.ms,0),cap=j.c[0]==='note'||j.c[0]==='at'?1500:620;if(sum>cap)out.forEach(o=>{o.ms*=cap/sum;o.v=cap/sum;});return out;}
 let cur_=null;
 function fin(){cancelAnimationFrame(raf);raf=0;if(cur_){cur_.forEach(o=>done(o.e));cur_=null;}Q.forEach(j=>{if(j.svg)kids(j.svg).forEach(done);else mark(j.host,j.c);});Q=[];hold=0;last=0;rest();}
 function tick(t){if(!last)last=t;let dt=Math.min(70,t-last)*(SP[mode]||9);last=t;
  if(hold>0){hold-=dt;raf=requestAnimationFrame(tick);return;}
  while(dt>0){if(!cur_||!cur_.length){if(!Q.length){cur_=null;break;}cur_=open(Q.shift());continue;}
   const o=cur_[0];o.at=(o.at||0)+dt;
   if(o.f){const u=Math.min(1,o.at/o.ms);o.e.style.opacity=u;if(u<1){dt=0;break;}dt=o.at-o.ms;done(o.e);cur_.shift();continue;}
   if(o.z&&!o.pe)scrib(o);
   if(o.pre===undefined){const a=where(o,0);if(!a){done(o.e);cur_.shift();continue;}const z=Z();if(px===null){px=a[0]+80*z;py=a[1]+70*z;}const d=Math.hypot(a[0]-px,a[1]-py)/z;o.fr=[px,py,a[0],a[1]];o.pre=(d<14?9:Math.min(300,50+d*.55))*(o.v?Math.max(.45,o.v):1);}
   if(o.at<o.pre){const u=o.at/o.pre,q=u*u*(3-2*u);put(o.fr[0]+(o.fr[2]-o.fr[0])*q,o.fr[1]+(o.fr[3]-o.fr[1])*q,Math.sin(Math.PI*u)*Math.min(12,o.pre/16)*Z(),o.mk?'#e8b400':o.c);dt=0;break;}
   const u=Math.min(1,(o.at-o.pre)/o.ms);o.e.style.opacity=1;(o.pe||o.e).style.strokeDashoffset=o.L*(1-u);const w=where(o,o.L*u);if(w)put(w[0],w[1],0,o.mk?'#e8b400':o.c);if(u<1){dt=0;break;}dt=o.at-o.pre-o.ms;done(o.e);cur_.shift();}
  if(cur_||Q.length)raf=requestAnimationFrame(tick);else{raf=0;last=0;rest();}}
 function run(hosts,ms){const J=jobs(hosts);if(!J.length)return;J.forEach(j=>j.svg&&kids(j.svg).forEach(prime));if(!SP[mode]||document.hidden){J.forEach(j=>j.svg&&kids(j.svg).forEach(done));clearTimeout(run.t);const s=now();run.p=J.filter(j=>!j.svg);run.t=setTimeout(()=>{if(s===now()&&run.p)run.p.forEach(j=>mark(j.host,j.c));run.p=null;},ms);return;}
  Q=Q.concat(J);if(!raf){hold=ms*SP[mode];last=0;raf=requestAnimationFrame(tick);}}
 const wipe=h=>{(h.__ink||[]).forEach(e=>e.remove());h.__ink=[];Q=Q.filter(j=>j.host!==h);if(run.p)run.p=run.p.filter(j=>j.host!==h);};
 const free=(s)=>$$('svg.pn,.ink0',s).filter(e=>!e.closest('.st'));
 new MutationObserver(R=>{const S=now(),E=[],A=[];let on=0;R.forEach(r=>{const t=r.target,was=' '+(r.oldValue||'')+' ',c=t.classList;if(!c)return;
   if(c.contains('slide')){if(was.includes(' on ')&&!c.contains('on')){fin();run.p=null;$$('[data-ink]',t).forEach(wipe);}if(t===S&&c.contains('on')&&!was.includes(' on '))on=1;return;}
   if(!c.contains('st')||!S.contains(t))return;const w=was.includes(' show '),h=c.contains('show');if(h&&!w)A.push(t);if(w&&!h){if(t.dataset.ink)wipe(t);else if(cur_||Q.length)fin();}});
  if(on){const sh=$$('.st.show',S);if(sh.length){const m=mode;mode='off';run([...free(S),...sh.filter(x=>x.dataset.ink)],850);mode=m;}else run(free(S),620);return;}
  A.forEach(t=>{if(t.dataset.ink)E.push(t);else E.push(...(t.matches('svg.pn')?[t]:$$('svg.pn',t).filter(x=>x.closest('.st')===t)));});
  if(E.length){if(cur_||Q.length)fin();const other=A.some(t=>!t.dataset.ink);run(E.sort((a,b)=>a.compareDocumentPosition(b)&4?-1:1),other?($('.shut',S)?60:E.some(x=>x.dataset.ink)?720:380):40);}}).observe(stage,{subtree:true,attributes:true,attributeOldValue:true,attributeFilter:['class']});
 const busy=()=>!!(cur_||Q.length);
 const NX='button,a,input,select,textarea,label,.mc,.calc,.term,.act,.kp,.hands';
 addEventListener('keydown',e=>{if(!busy()||typing(e)||!['ArrowLeft','PageDown',' '].includes(e.key))return;e.preventDefault();e.stopImmediatePropagation();fin();},true);
 addEventListener('click',e=>{if(!busy())return;const t=e.target;if(t.closest('#bNext')||t.closest('#stage')&&!t.closest(NX)){e.preventDefault();e.stopImmediatePropagation();fin();}},true);
 const b=document.createElement('button');b.id='bPen';b.type='button';b.title='קצב הכתיבה של העיפרון';const lab=()=>{b.textContent='✏️ '+NM[mode];};lab();$('#bPrev').after(b);b.onclick=()=>{fin();mode=ORD[(ORD.indexOf(mode)+1)%4];lab();try{localStorage.setItem('tc-pen',mode);}catch(e){}};
 document.addEventListener('visibilitychange',()=>{if(document.hidden)fin();});
 window.__pen={busy,fin,flush(){fin();clearTimeout(run.t);if(run.p){run.p.forEach(j=>mark(j.host,j.c));run.p=null;}P.style.opacity=0;}};
 {const S=now();setTimeout(()=>{if(S===now()&&!busy())run(free(S),0);},300);}})();

/* meeting 7: design the disaster. Three people, two moves each: check, then send. The class decides who moves next. */
$$('.race7').forEach(g=>{const P=$$('.rc7p',g),K=$('.rc7k b',g),T=$('.rc7t',g),M=$('.rc7m',g),won={};let st,ps,sent,got;
 const nm=p=>$('b',p).textContent.trim();
 function reset(){st=1;sent=0;got=0;ps={};P.forEach(p=>{p.className='rc7p';$('.rc7s',p).textContent='עוד לא פתחו את המסך';const b=$('.rc7b',p);b.textContent='1. בודקים: כמה נשאר?';b.disabled=false;});K.textContent='1';K.parentElement.className='rc7k';T.innerHTML='<i>סדר הלחיצות יופיע כאן, מימין לשמאל.</i>';M.textContent='כל אחד בודק, ואז שולח. מי זז עכשיו? אתם מחליטים.';}
 function log(p,t,c){if($('i',T))T.innerHTML='';const s=document.createElement('span');s.className=c;s.textContent=nm(p)+' '+t;T.appendChild(s);}
 P.forEach(p=>$('.rc7b',p).addEventListener('click',()=>{const w=p.dataset.w,b=$('.rc7b',p),S=$('.rc7s',p);
  if(ps[w]===undefined){ps[w]=st;S.textContent='על המסך: נשאר '+Math.max(0,st);p.classList.add(st>0?'see':'no');log(p,'👁 '+Math.max(0,st),'c');if(st>0){b.textContent='2. שולחים הזמנה';return;}b.textContent='אזל';b.disabled=true;sent++;}
  else{st--;got++;sent++;K.textContent=st;K.parentElement.classList.toggle('neg',st<0);p.classList.remove('see');p.classList.add('got');S.textContent='✔ ההזמנה התקבלה';b.textContent='נשלח';b.disabled=true;log(p,'✔ שלח','s');}
  if(sent===3){if(!won[got]){won[got]=1;const li=$('[data-g="'+got+'"]',g);li.classList.add('ok');if(window.__burst)window.__burst(li,16);}
   M.innerHTML=got===3?'<b>שלושה אישורים, דג אחד.</b> אף אחד לא שיקר, ואף אחד לא קיבל שגיאה.':got===2?'<b>שניים קיבלו.</b> השלישי בדק מאוחר מספיק כדי לראות את האמת.':'<b>רק אחד קיבל.</b> הוא בדק ושלח לפני שהאחרים הסתכלו.';}}));
 $('.rc7x',g).addEventListener('click',reset);reset();});
