# Lesson summary PDF. Run: python3 build_summary.py 1  ->  ../lectures/lecture-N/summary.pdf (David font, printed by headless Chrome)
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
MODE = 'pdf'
LESSON = int(sys.argv[1]) if len(sys.argv) > 1 else 1
KIT = os.path.join(H, 'frozen', f'l{LESSON}')   # a taught lesson uses the kit as it was in class
K = lambda f: open(os.path.join(KIT, f), encoding='utf8').read() if os.path.exists(os.path.join(KIT, f)) else R(f)
exec(K('content_a.py')); exec(R('content_g.py')); exec(R(f'content_l{LESSON}.py'))
from pdfkit import *
SKIP = {'s-how'}
CSS = BASE + '''
.en{direction:ltr;unicode-bidi:isolate}.blt{padding-right:6mm;margin:0 0 1.4mm}.big3,.big4,.big2{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.ic,.emo{display:none}.st{}
.ladder .rung span.rn{flex:none}.rung>span:last-child{flex:1}.onep .opr{display:flex;gap:3mm;border-bottom:.25mm solid var(--line);padding:.6mm 0}.opr b{min-width:34mm;color:var(--navy)}
.steps{padding-right:6mm}.more-c{display:block}

@page:first{margin:0;@bottom-center{content:none}}
.cover{height:297mm;width:210mm;padding:40mm 24mm 24mm;background:linear-gradient(160deg,#0f1b33 0%,#1b2d55 60%,#27447f 100%);color:#fff;position:relative;break-after:page}
.c-top{font-size:16pt;color:#7fe3d6;font-weight:700}.c-title{font-size:38pt;line-height:1.15;margin:14mm 0 4mm;font-weight:700}
.c-sub{font-size:17pt;color:#d6e0f7;line-height:1.35}.c-line{width:60mm;height:3mm;background:var(--coral);margin:10mm 0;border-radius:2mm}
.c-meta{font-size:13.5pt;color:#c8d4f2;line-height:1.5}.c-author{position:absolute;right:24mm;left:24mm;bottom:24mm;font-size:12.5pt;color:#ffd37a;line-height:1.5}
.c-mail{color:#c8d4f2;direction:ltr;text-align:right}
.toc ol{columns:2;line-height:1.45}
h1 .sn{display:inline-block;background:var(--navy);color:#fff;border-radius:50%;width:9mm;height:9mm;line-height:9mm;text-align:center;margin-left:3mm;font-size:12.5pt}
.pq{font-weight:700;color:#2a3858}.pl{padding-right:6mm}
.row{display:flex;gap:3mm}.row>*{flex:1 1 0;min-width:0}.col{display:block}
.card{border:.25mm solid var(--line);border-radius:1.6mm;padding:1.4mm 2.4mm;margin:0 0 1.6mm;break-inside:avoid;background:#fff}
.dn,.ct{display:block;font-weight:700;color:var(--navy)}.ct{color:#c4421f}
.den{direction:ltr;unicode-bidi:isolate;font-weight:400;font-size:10.4pt;color:var(--mut)}
.demo{background:#eef7f6;border-radius:1.2mm;padding:.8mm 2mm;margin-top:.8mm}.demo b{color:#087469}
.band{border-radius:1.2mm;padding:1.2mm 2.6mm;margin:1.2mm 0;background:#f1ece0;break-inside:avoid}
.band.dg{background:#fff7e0;border-right:1.2mm solid #f0b429}.band.note{background:#eef2ff;border-right:1.2mm solid var(--navy)}
.band.trap{background:#fde8e6;border-right:1.2mm solid #e0454f}.band.tip{background:#eaf6ff;border-right:1.2mm solid #2f8fd6}
.band.ans{background:var(--incbg);border-right:1.2mm solid var(--inc);font-weight:700}
.qstem{font-weight:700;margin-bottom:1mm}.qstem .eq{text-align:center;font-size:13.6pt}
ol.steps{margin:.6mm 0 1.4mm;padding-right:6mm}ol.steps li{margin-bottom:.7mm}
table.tbl2{width:100%;margin:1mm 0 2mm;font-size:11pt}.tbl2 th{background:var(--navy);color:#fff;text-align:right;padding:.9mm 2mm}.tbl2 th .m,.tbl2 th i{color:#fff}
.tbl2 td{padding:.8mm 2mm;border-bottom:.25mm solid var(--line);vertical-align:middle}
.gqp{width:auto;min-width:50%;direction:ltr}.gqp td,.gqp th{text-align:center}
.mc{border:.25mm solid var(--line);border-radius:1.6mm;padding:1.4mm 2.2mm;break-inside:avoid;margin-bottom:1.5mm}
.mc .q{font-weight:700}.mc button.o{display:block;width:100%;border:0;background:none;font:inherit;color:inherit;text-align:right;padding:0}
.mc button.o.correct{font-weight:700;color:#107c41}.mc .w{background:#eef2ff;border-radius:1.2mm;padding:.8mm 2mm;margin-top:.8mm}
.tryp{border-right:1mm solid var(--coral);padding:.4mm 2.4mm;margin:0 0 1.8mm;break-inside:avoid}.tryp p{margin:0 0 .5mm}.tsl{color:#2a3858}
.wk{display:block}.wkr{margin:0 0 1mm;break-inside:avoid}.wn b{display:inline-block;min-width:5mm;color:#c4421f}.wn{display:block}
.rule{background:#eef2ff;border:.3mm solid var(--navy);border-radius:1.6mm;padding:1.2mm 2.4mm;margin:1.2mm 0;break-inside:avoid;text-align:center}
.rule .eq{text-align:center;font-size:14pt}.rl{font-weight:700;color:#c4421f}
.vs,.flow4,.rules,.splitg{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.flow4{grid-template-columns:repeat(4,1fr)}.rules{grid-template-columns:repeat(3,1fr)}
.fn{display:inline-block;background:var(--coral);color:#fff;border-radius:50%;width:6mm;height:6mm;line-height:6mm;text-align:center;font-weight:700;margin-left:1.5mm}
.flow4 b{display:inline}.flow4 p{font-size:10.8pt}
.ladder .rung{display:flex;gap:3mm;border-bottom:.25mm solid var(--line);padding:.6mm 0}.rn{display:inline-block;color:#fff;border-radius:50%;width:6mm;height:6mm;line-height:6mm;text-align:center;font-weight:700}
.rung b{min-width:38mm}
.diagw{text-align:center;break-inside:avoid;margin:1mm 0}svg.diag{width:96mm;max-width:100%;height:auto;direction:ltr;font-family:"David"}svg.diag .mi{font-family:"Times New Roman",Times,serif;font-style:italic}
.anat{direction:ltr;display:flex;justify-content:center;gap:2mm;font-size:22pt;font-weight:700;align-items:flex-end}.anat .pc{display:flex;flex-direction:column;align-items:center}
.anat .tag{font-size:9.6pt;direction:rtl;background:#eef2ff;border-radius:1mm;padding:0 1.5mm}
.mach{direction:ltr;text-align:center;font-size:14pt;font-weight:700}.mach span{margin:0 1.5mm}.mach .box{border:.3mm solid var(--navy);border-radius:1.5mm;padding:.5mm 3mm}
.fruit{direction:ltr;text-align:center}.fruit svg{width:6mm;height:6mm}
.twoway{display:flex;gap:4mm;justify-content:center;align-items:center;direction:rtl}.tw-a{display:flex;flex-direction:column;font-size:10pt;font-weight:700}
.gl{border-right:1mm solid var(--coral);padding:.6mm 2.2mm;margin:0 0 1.6mm;break-inside:avoid;font-size:10.8pt;line-height:1.25}
.gl .th{font-weight:700;color:var(--navy);font-size:11.6pt}.gl small{color:var(--mut);direction:ltr;unicode-bidi:isolate;margin-right:1.5mm;font-size:9.8pt}.gl p{margin:0 0 .3mm}
.glc{columns:2;column-gap:5mm}
.goal{color:#087469;font-size:10.8pt;margin:-.4mm 0 1mm}
'''
CSS2 = '''
/* lesson 2 */
.mflow{background:#f6f2ea;border-radius:1.4mm;padding:1.2mm 2.4mm;line-height:1.5}.mflow span{font-weight:700;color:var(--navy)}
.sqlb{border:.25mm solid #cdd5ea;border-radius:1.4mm;margin:0 0 1.4mm;break-inside:avoid;overflow:hidden}
.sqlb code{display:block;direction:ltr;text-align:left;font-family:Menlo,Consolas,monospace;font-size:9.4pt;line-height:1.4;background:#fbfcfe;padding:1mm 2.4mm;white-space:pre-wrap}
.sqlo{padding:.6mm 2.4mm;font-size:10.6pt}.sok{color:#0d5c30;font-weight:700}.serr{color:#b8391f;font-weight:700}.serr bdi{font-family:Menlo,Consolas,monospace;font-size:9.2pt}
.sk{color:#1d4fa8;font-weight:700}.ss{color:#b3541e}.sd{color:#0b7a6e;font-weight:700}.sc{color:#8a93aa}
.mock{border:.25mm solid #8a96b4;border-radius:1.4mm;margin:0 0 1.6mm;break-inside:avoid;overflow:hidden}.mock .mb{background:#e8eefb;color:var(--navy);font-weight:700;padding:.4mm 2.4mm;display:flex;justify-content:space-between;font-size:10.4pt}
.mock .mb small{color:#a86703}.mock .mi{padding:.6mm 1.6mm}.mock table{width:100%;margin:0}.mock .tbl2{font-size:10.4pt}
.twot{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.twot.t3{grid-template-columns:repeat(3,1fr)}.cnt{font-weight:700;font-size:10.4pt;text-align:center}
.mini{border-collapse:collapse;font-size:10pt;margin:.6mm auto}.mini td,.mini th{border:.25mm solid #d9dfec;padding:.2mm 1.6mm}.mini th{background:#eef2ff}
.st.mk{font-weight:700}.qmark{font-weight:700;color:#c4421f;text-align:center}
.layers,.bins,.press,.kpis,.dossier,.stair{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin:1mm 0 1.6mm}.kpis,.stair{grid-template-columns:repeat(4,1fr)}.dossier{grid-template-columns:repeat(5,1fr)}
.ly,.bin,.clip,.kpi,.ds,.stp{border:.25mm solid var(--line);border-radius:1.4mm;padding:1.2mm 2mm;break-inside:avoid;background:#fff}
.ly b,.bin b,.ds b,.stp b{display:block;color:var(--navy)}.lyx{font-style:italic;color:var(--mut)}.ly em,.ds em{font-style:normal;font-weight:700;color:#087469;font-size:10.2pt}
.lye,.bne,.dse,.pz,.me,.pic-e,.ge,.gdoor,.gguard,.kqa,.sc-e{display:none}
.chips span{display:inline-block;background:#eef2ff;border-radius:2mm;padding:0 1.6mm;margin:.3mm;font-size:10.4pt}
.kpi b{font-size:15pt;color:var(--navy)}.kpi span{display:block;font-size:10.4pt}
.pq{font-weight:700}.ps{font-size:9.8pt;color:var(--mut);border-top:.25mm solid var(--line);margin-top:.6mm;padding-top:.4mm}
.mail{border:.25mm solid #cdd5ea;border-radius:1.4mm;padding:1.2mm 2.4mm;margin-bottom:1.6mm}.mh{display:flex;flex-direction:column;font-size:10.4pt;color:var(--mut)}.kql{padding-right:6mm}
.kpt{display:inline-block;background:var(--coral);color:#fff;border-radius:2mm;padding:0 1.4mm;font-size:9.6pt;margin-right:1.4mm}
.qcard,.quote{font-weight:700}.qwho{font-size:10.4pt;color:var(--mut)}
.phones{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.phone{border:.5mm solid var(--navy);border-radius:3mm;padding:1.2mm 2.4mm}.pbar{font-weight:700;color:var(--navy)}.pc,.pmsg{display:block;margin:.4mm 0}.pav{display:none}.pln{display:block;font-weight:700;color:#087469}
.gate{display:grid;grid-template-columns:1.2fr .5fr 1fr;gap:2mm;align-items:center}.gcard{display:flex;gap:2mm;justify-content:space-between;border-bottom:.25mm solid var(--line);padding:.4mm 0}
.stamp.ok{color:#0d5c30;font-weight:700}.stamp.no{color:#b8391f;font-weight:700}.gg{text-align:center;border:.3mm dashed var(--navy);border-radius:1.4mm;padding:1mm}.gg b{display:block}.gin{background:#dcf5e6;border-radius:1mm;padding:0 1.6mm;margin:.4mm 0}
.crule{text-align:center}.crule b{display:block;color:var(--navy)}.rsql bdi{font-family:Menlo,Consolas,monospace;font-weight:700;color:#1d4fa8}.rbis,.rsrc{font-size:10.4pt}
.sqlchip code{font-family:Menlo,Consolas,monospace;direction:ltr;display:block;text-align:left}
.wcard{text-align:center}.wcard .why1{margin:.4mm 0}.sbub{display:inline-block;background:var(--navy);color:#fff;border-radius:2mm;padding:0 2mm;font-weight:700}.sbub.bad{background:#e0452b}.sbub.ok{background:#25a65f}
.zero{direction:ltr;font-family:Menlo,Consolas,monospace;font-weight:700}.z0{color:#e0452b}
.rcpt{border:.3mm dashed #8a96b4;padding:1.4mm 3mm;width:80mm;margin:0 auto 1.6mm;font-family:Menlo,Consolas,"David",monospace;break-inside:avoid}.rh .mk{display:flex;flex-direction:column;text-align:center}
.rl .mk{display:grid;grid-template-columns:1fr 18mm 10mm}.rl i{font-style:normal;color:#4a2fc0;font-size:10pt}.rt{display:flex;justify-content:space-between;border-top:.3mm solid var(--ink);font-weight:700}
.tool,.fkc{direction:ltr}.tbar{font-weight:700}.tb{border:.25mm solid #0f9d90;border-radius:1mm;padding:0 1.4mm;font-family:Menlo,Consolas,monospace}
.dd td,.dd th{font-size:10.2pt}.def.fam1,.def.fam2{border-top:1mm solid var(--coral)}
table.inst{width:auto;min-width:60%}
.wnote,.wtab,.wsql,.wdash,.wchip,.wstrip,.lanes{display:none}
.fig{margin:1.5mm 0 2.5mm;text-align:center;break-inside:avoid}.fig img{width:100%;border:.3mm solid var(--line);border-radius:2mm}.fig figcaption{font-size:10pt;color:var(--mut);margin-top:.6mm}
.fins{display:flex;gap:2mm;flex-wrap:wrap;margin:1mm 0 1.6mm}.fin{flex:1 1 45%;break-inside:avoid}.finh{font-weight:700;font-size:10.4pt;color:var(--navy)}.finh span{color:#087469}
table.fint{font-size:10.2pt;margin:.4mm 0}table.fint td{padding:.4mm 1.6mm}.fint .fg,.fint .fset{background:#dcf5e6;color:#0d5c30;font-weight:700}.fint .fr{background:#fde8e6;color:#b8391f;font-weight:700}
.fint tr.fout td{color:#a0a8ba;text-decoration:line-through}.fint tr.fwarn td{background:#fde8e6}
.fint .p1,.mini .p1{background:#e3edff}.fint .p2,.mini .p2{background:#fff0d2}.fint .p3,.mini .p3{background:#dcf5e6}.fint .p4,.mini .p4{background:#ece8ff}.fint th.p1,.fint th.p2,.fint th.p3,.fint th.p4{color:#16213a}
.cheat{display:grid;grid-template-columns:1fr 1fr;gap:2mm}.chc{border:.25mm solid var(--line);border-radius:1.4mm;padding:1mm 2mm;break-inside:avoid}.chh span{display:none}.chh b{color:var(--navy)}
.cht,.chx{display:block;direction:ltr;text-align:left;font-family:Menlo,Consolas,monospace;font-size:9pt;white-space:pre-wrap;margin:.4mm 0}.chx{color:#3b4a6b}
.phd{font-family:"David";font-weight:700;border:.25mm solid var(--navy);border-radius:1mm;padding:0 1mm}.phd.p1{background:#e3edff}.phd.p2{background:#fff0d2}.phd.p3{background:#dcf5e6}.phd.p4{background:#ece8ff}
.cp{font-weight:700;border:.25mm solid var(--navy);border-radius:1mm;padding:0 1mm}
.board{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}.bcol{border:.25mm solid var(--line);border-radius:1.4mm;padding:1mm 2mm}.bch{display:block;color:var(--navy)}.bcard{display:block;margin:.8mm 0;break-inside:avoid}.bcard>b{display:block}.bce{display:none}.bcard>span{display:block;font-size:10.2pt}
table.perm td,table.perm th{text-align:center}.dneed{font-size:10.2pt}
.opts{font-size:10.6pt}.blankc{min-width:40mm}.pkq{list-style:none;padding-right:2mm}.cq{margin:1mm 0 .2mm}
.key{border-right:1mm solid #25a65f;padding:.4mm 2.4mm;margin:0 0 2mm;break-inside:avoid}.key>b{display:block;color:var(--navy);font-size:12pt}.keyp .mc .q{font-weight:700}
.tocx{color:var(--mut);margin-top:1mm}.ka{margin:.4mm 0}.kw{background:#eef2ff;border-radius:1.2mm;padding:.8mm 2mm}
'''
if LESSON >= 2: CSS += CSS2   # lesson 1 keeps its print styles as taught
if LESSON >= 6: CSS += '''
.txc,.nc{margin:.8mm 0}.txc>*,.dn>*,.wlsum>*,.wlsum>div>*{margin-left:2mm}.txc>b,.dn>b{color:var(--navy)}.nc>small{font-weight:700;color:var(--navy);margin-left:2mm}.nc>.ico{display:none}.nc>p{display:inline}
.dec{margin:1.5mm 0 2.5mm}.dec>i{display:block;margin-right:6mm;font-style:normal}.wlsum{display:flex;gap:3mm;align-items:baseline;margin:1.5mm 0}.wlsum i{font-style:normal}.wlsum b{font-size:14pt;color:var(--navy)}
.tline>.tlp,.tlp{display:inline-block;margin-left:5mm}.tlp>b,.tlp>span{margin-left:1.4mm}.phm{margin:.6mm 0}.phm small{margin-right:2mm;color:var(--mut)}
.fm{direction:ltr;text-align:left;border:.25mm solid var(--line);border-radius:1.4mm;padding:1.4mm 3mm}.fm label{display:block;font-size:9.6pt;color:var(--mut)}.fm u{display:block;text-decoration:none;font-weight:700;margin-bottom:.8mm}
.fbtn{display:inline-block;border:.25mm solid var(--navy);border-radius:1mm;padding:0 2mm;font-size:10pt;font-weight:700;color:var(--navy);margin:.6mm 0}
code.dcode{display:block;direction:ltr;text-align:left;font-size:9.6pt;line-height:1.5}
'''
import base64, io, subprocess, tempfile
from PIL import Image
AV = lambda b: re.sub(r'<!--QV-->.*?<!--/QV-->', '', b, flags=re.S).replace('<!--AV-->', '').replace('<!--/AV-->', '')
QV = lambda b: (re.search(r'<!--QV-->(.*?)<!--/QV-->', b, re.S) or re.search(r'(.*)', b, re.S)).group(1)
PRACTICE = [x for x in SL if x['id'].startswith('q-')] if LESSON >= 2 else []   # lesson 1 keeps its summary as taught
FIGS = globals().get('SUMMARY_FIGS', {})


def shoot(ids):
    # pictures of chosen slides, fully revealed, from the built deck
    deck = os.path.abspath(os.path.join(H, '..', 'lectures', f'lecture-{LESSON}', 'presentation.html'))
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR')); out = {}
    for i, sid in enumerate(ids):
        png = os.path.join(d, f'{i}.png')
        try:
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/u{i}', '--window-size=1280,778', '--hide-scrollbars', '--virtual-time-budget=6000', f'--screenshot={png}', f'file://{deck}?all#{sid}'], capture_output=True, timeout=180)
        except subprocess.TimeoutExpired:
            continue
        if not os.path.exists(png): continue
        im = Image.open(png).convert('RGB').crop((40, 104, 1240, 690)); b = io.BytesIO(); im.save(b, 'JPEG', quality=86)
        out[sid] = base64.b64encode(b.getvalue()).decode()
    return out


from pdfkit import CHROME as _C
CHROME = _C
PICS = shoot(list(FIGS)) if FIGS else {}
FIG = lambda sid: (f'<figure class="fig"><img src="data:image/jpeg;base64,{PICS[sid]}" alt=""><figcaption>{TX(FIGS[sid])}</figcaption></figure>' if sid in PICS else '')
parts = {}
for s in SL:
    if s['id'] in SKIP or s in PRACTICE: continue
    parts.setdefault(s['part'], []).append(s)
TOTAL = max(k for k in parts if k)
front = ''.join(f'<h3>{TX(s["h"])}</h3>{FIG(s["id"])}{AV(s["body"])}' for s in parts.get(None, []))
body = f'<section class="part"><h1>לפני שמתחילים</h1>{front}</section>' if front else ''
for nn in range(1, TOTAL + 1):
    op = next(s for s in parts[nn] if s['kind'] == 'opener')
    inner = f'<p class="pq">{TX(op["q"])}</p><p>{TX(op.get("note") or "")}</p><ul class="pl">' + ''.join(f'<li>{TX(x)}</li>' for x in op['learn']) + '</ul>'
    for s in parts[nn]:
        if s['kind'] == 'opener': continue
        inner += f'<h3>{TX(s["h"])}</h3>' + FIG(s['id']) + AV(s['body'])
    body += f'<section class="part"><h1><span class="sn">{nn}</span>{op["h"]}</h1>{inner}</section>'
if PRACTICE:
    body += '<section class="part"><h1>תרגילים מסכמים</h1>' + ''.join(f'<h3>{TX(x["h"])}</h3>' + QV(x['body']) for x in PRACTICE) + '</section>'
    def keyof(b):
        a = AV(b)
        m = re.search(r'<button class="o correct"[^>]*>(.*?)</button>', a, re.S)
        if m:
            w = re.search(r'<div class="w">(.*?)</div>', a, re.S)
            return f'<p class="ka"><b>התשובה:</b> {m.group(1)}</p>' + (f'<p class="kw">{w.group(1)}</p>' if w else '')
        return re.sub(r'^(\s*<p>.*?</p>)+', '', a, flags=re.S)
    key = ''.join(f'<div class="key"><b>{TX(x["h"])}</b>' + keyof(x['body']) + '</div>' for x in PRACTICE if '<!--AV-->' in x['body'])
    body += f'<section class="part keyp"><h1>פתרונות לתרגילים המסכמים</h1><p>' + TX('נסו קודם לבד. לכל תשובה מצורף ההסבר.') + f'</p>{key}</section>'
used = set(re.findall(r'data-t="(\w+)"', ''.join(s['body'] for s in SL)))
gl = ''.join(f'<div class="gl"><div class="th">{g["h"]}<small>{g["en"]}</small></div><p><b>בפשטות:</b> {TX(g["p"])}</p><p><b>בלשון מקצועית:</b> {TX(g["f"])}</p><p><b>דוגמה:</b> {TX(g["ex"])}</p><p><b>שימו לב:</b> {TX(g["tr"])}</p></div>' for k, g in ((k, G[k]) for k in (globals().get('GL_LESSON') or list(G))))
body += f'<section class="part"><h1>מילון מושגים</h1><div class="glc">{gl}</div></section>'
body += f'<section class="part"><h1>במפגש הבא: {LMETA["next_h"]}</h1><p>' + TX(LMETA['next_t']) + '</p></section>'
cover = (f'<div class="cover"><div class="c-top">{INST}</div><div class="c-title">{LMETA["h1"][0]} {LMETA["h1"][1]}</div>'
         f'<div class="c-sub">{COURSE}: סיכום מורחב של מפגש {LESSON}. {LMETA["cover"]}</div><div class="c-line"></div>'
         '<div class="c-meta">' + TX(LMETA.get('cover_meta', 'כל ההגדרות, הדוגמאות, הפעילויות עם התשובות והנימוקים, שאלות לכיתה, התרגילים המסכמים, ומילון מושגים.')) + '</div>'
         f'<div class="c-author">ד״ר שי צבאן<div class="c-mail">shay.tsaban@gmail.com</div></div></div>')
toc = ('<div class="toc"><h1>תוכן העניינים</h1><ol>' + ''.join(f'<li>{next(s for s in parts[k] if s["kind"] == "opener")["h"]}</li>' for k in range(1, TOTAL + 1)) + '</ol>'
       + ('<p class="tocx">' + TX('ובסוף: תרגילים מסכמים, פתרונות עם הסברים, ומילון מושגים.') + '</p>' if PRACTICE else '') + '</div>')
page = f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>{COURSE} | מפגש {LESSON} | סיכום</title><style>{CSS}</style></head><body>{cover}{toc}{body}</body></html>'
page = re.sub(r'<button class="rcard"[^>]*>.*?</button>', '', page, flags=re.S)
page = page.replace('href="bistro.sql"', f'href="{SITE}lectures/lecture-{LESSON}/bistro.sql"').replace('href="homework.html"', f'href="{SITE}lectures/lecture-{LESSON}/homework.html"').replace(' download>', '>')
to_pdf(page, os.path.join(H, '..', 'lectures', f'lecture-{LESSON}', 'summary.pdf'), 12000)
