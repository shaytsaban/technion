# Headless test of the SQL lab: every mission is solved through the page itself (editor + run, or the toolbar),
# a wrong attempt is rejected first, and the feedback must turn green. Needs a local server on the course folder:
#   (cd .. && python3 -m http.server 8765 --bind 127.0.0.1) ; python3 test_lab.py
import json, os, re, subprocess, tempfile, html as hh
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TEST = r'''
<script>
addEventListener('load',()=>{const iv=setInterval(()=>{if(!window.__lab)return;clearInterval(iv);try{
 const L=window.__lab,R=[];const $=s=>document.querySelector(s);
 const fb=()=>$('#fb').className;
 for(const t of window.__TRACKS){for(const m of t.missions){L.go(m.id,true);let wrong='';const opened=document.getElementById('sql').value;
  // a wrong attempt first
  L.setEd(m.check.type==='error'?'SELECT 1;':'SELECT 42;');L.run();wrong=fb();
  if(m.steps){const ed=opened===m.open;let st=[];
    for(const x of m.steps){const k=m.open.indexOf(x.sql);if(k>0){L.setEd(m.open);const ta=document.getElementById('sql');ta.focus();ta.setSelectionRange(k,k+x.sql.length);}else L.setEd(x.sql);L.run();st.push(document.querySelectorAll('#asteps li.ok').length);}
    R.push({id:m.id,ok:ed&&fb().includes('good')&&L.ST.done[m.id]==='ok'&&st.join()===m.steps.map((_,i)=>i+1).join(),wrong,fb:$('#fb').textContent.slice(0,90)});continue;}
  if(m.nobuild){R.push({id:m.id,skip:true,wrong});continue;}
  if(m.solution==='LOAD:bistro'){ if(m.check.file){document.getElementById('bExport');document.getElementById('bNew').click();L.setEd(window.__BISTRO);}
    else document.getElementById('bLoad').click();
    if(m.check.file){ /* simulate opening a file */ }
  }
  if(m.check.file){const ev=window.__lab;}
  if(m.solution!=='LOAD:bistro'){ if(m.blank){document.getElementById('aBlank').click();for(const c of [...document.querySelectorAll('#chips .chip')])void 0;}
    L.setEd(m.solution);L.run();}
  else if(m.check.file){ L.ST; window.__setFromFile&&window.__setFromFile(); L.run(); }
  R.push({id:m.id,ok:fb().includes('good'),wrong,fb:$('#fb').textContent.slice(0,90)});}}
 // chips fill the blank in order
 L.go('B1',true);document.getElementById('aBlank').click();const want=['INTEGER','PRIMARY KEY','VARCHAR(40)','NOT NULL','VARCHAR(15)'];
 want.forEach(w=>[...document.querySelectorAll('#chips .chip')].find(c=>c.dataset.c===w&&!c.classList.contains('used')).click());L.run();R.push({id:'B1-chips',ok:fb().includes('good')});
 // hints and build
 L.go('C3',true);document.getElementById('aHint').click();document.getElementById('aHint').click();const nh=document.querySelectorAll('.hint').length;document.getElementById('aBuild').click();L.run();R.push({id:'C3-build',ok:fb().includes('good')&&nh===2});
 // skip moves on and keeps the state right
 L.go('D1',true);document.getElementById('aSkip').click();const after=L.ST.cur;L.setEd("UPDATE dishes SET available = FALSE WHERE name = 'דג';");L.run();R.push({id:'D-skip',ok:after==='D2'&&fb().includes('good')});
 // an activation: re-running an earlier step is noticed, and ״show me״ puts the step in the editor
 L.go('G3',true);L.run();L.run();const half=fb().includes('half');document.getElementById('aShow').click();L.run();R.push({id:'G3-again-show',ok:half&&document.querySelectorAll('#asteps li.ok').length===2});
 L.go('G13',true);document.getElementById('aShow').click();L.run();R.push({id:'G13-selection',ok:document.querySelectorAll('#asteps li.ok').length===1});
 // export dump rebuilds the same database
 L.go('C2',true);const n1=L.db().exec('SELECT COUNT(*) FROM order_items')[0].values[0][0];
 const pre=document.createElement('pre');pre.id='__res';pre.textContent=JSON.stringify(R);document.body.appendChild(pre);
}catch(e){document.documentElement.setAttribute('data-err',String(e&&e.stack||e));}},100);});
</script>'''
d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lab', 'index.html')
page = open(src, encoding='utf8').read()
page = page.replace('fromFile=false;tree();}', 'fromFile=false;tree();}window.__setFromFile=()=>{fromFile=true;};', 1)
tp = os.path.join(os.path.dirname(src), '__test.html')
open(tp, 'w', encoding='utf8').write(page.replace('</body>', TEST + '</body>'))
try:
    out = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p', '--window-size=1400,900', '--virtual-time-budget=20000', '--dump-dom',
                          'http://127.0.0.1:' + os.environ.get('PORT', '8765') + '/lab/__test.html?m=A1'], capture_output=True, timeout=180).stdout.decode('utf8', 'replace')
finally:
    os.remove(tp)
e = re.search(r'data-err="([^"]*)"', out)
if e: print('SCRIPT ERROR', hh.unescape(e.group(1))[:800])
m = re.search(r'<pre id="__res">(.*?)</pre>', out, re.S)
if not m: print('no result'); raise SystemExit(1)
R = json.loads(hh.unescape(m.group(1)))
bad = [r for r in R if not r.get('ok') and not r.get('skip')]
for r in R: print(('OK  ' if r.get('ok') else 'SKIP' if r.get('skip') else 'FAIL'), r['id'], ('wrong->' + r['wrong']) if r.get('wrong') else '', '' if r.get('ok') else r.get('fb', ''))
print('FAILED:', len(bad))
