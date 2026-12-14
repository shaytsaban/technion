# Meeting 5. What meetings 3 and 4 did not reach, in the order the topics need each other:
# grouping (meeting 4 stopped after AVG, MIN and MAX), the junction table in SQL (meeting 3 stopped when it got its name),
# the full diagram, joins (they walk the paths of the diagram), commands that change and the model dossier, and the decision.
# Every slide that moved keeps its id; activations are track H in the lab (acts_l5.py).
import sqlite3 as _sq3
LMETA = dict(date='', draft=True, title='מהמודל המלא להחלטה',
             h1=('מהמודל המלא', 'להחלטה'),
             sub='משלימים את מה שהתחלנו במפגשים 3 ו-4: מקבצים שורות לערימות, מגדירים את טבלת הקישור ב-SQL, משרטטים את התרשים המלא, מחברים טבלאות בלי לטעות, וסוגרים שני תוצרים: תיק מודל הנתונים ועשר תשובות בדוקות לאולאף.',
             cover='קיבוץ, סינון קבוצות ושאילתה בתוך שאילתה; טבלת הקישור ב-SQL והחשבונית בשאילתה; התרשים המלא ומסלול לכל דרישה; צירוף טבלאות, צירוף ששומר שורות ושורות שמוכפלות בשקט; פקודות שמשנות, מילון נתונים ותיק המודל; שאילתה שכתב עוזר AI, והחלטה של אולאף.',
             next_h='מדרישה למערכת',
             next_t='במפגש 6 מחברים את כל מה שבנינו לשרשרת אחת: מסיפור משתמש, לטבלה, לשאילתה, למסך ולבדיקה. ורואים מה קורה כשחוליה אחת חסרה.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל שאילתה וכל פקודה עם התוצאה שלה, ההפעלות במסד, הפעילויות עם התשובות, דפי עזר ורשימות בדיקה, תרגילים מסכמים עם פתרונות בסוף, ומילון המושגים.'
SUMMARY_FIGS = {'c-group': 'קיבוץ: השורות מתחלקות לערימות, וכל ערימה הופכת לשורה אחת.', 'f-join': 'השאילתה שבונה את החשבונית: הטבלאות, השורות שהתאימו, והתוצאה.',
                'g-erd': 'התרשים המלא של ביסטרו אולאף.', 'd-fan': 'שורות שמוכפלות בשקט: הספירה קופצת בלי שום הודעת שגיאה.'}
LAB = '../../lab/'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


def LABGO(missions, n=0, title='עכשיו במעבדה'):
    """Cards that open the lab on a mission. missions: (id, title, line)."""
    cards = ''.join(f'<div class="labgo"><span class="le">🧪</span><div><b>{TX(mid + ". " + t)}</b><p>{TX(x)}</p></div><a class="abtn" href="{LAB}?m={mid}" target="_blank" rel="noopener">פותחים ←</a></div>' for mid, t, x in missions)
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(mid + ". " + t)}:</b> {TX(x)}</li>' for mid, t, x in missions) + '</ul>'
    return ST(n, f'<div class="labs">{cards}</div>') if n else f'<div class="labs">{cards}</div>'


THREAD_L = ['לקבץ', 'טבלת הקישור', 'התרשים המלא', 'לחבר טבלאות', 'פקודות ותיק', 'להחלטה']
SART.update({'f-sorta': '🧾', 'h-events': '⚡', 'q-s5': '🧭'})

AMUTA = set()


def AM(*ids):
    AMUTA.update(ids)


exec(R('content_bistro.py'))
exec(R('content_g2.py'))
exec(R('content_g4.py'))
T('script', 'סקריפט SQL (קובץ SQL)', 'SQL Script', 'קובץ טקסט רגיל, עם הסיומת .sql, ובו פקודות SQL אחת אחרי השנייה. מריצים אותו בכלי SQL, והוא בונה מסד או משנה אותו.',
  'קובץ המכיל רצף של פקודות SQL, המורצות לפי הסדר מול מסד נתונים, לשם הקמה, שינוי או טעינה של נתונים.',
  'הקובץ שהמעבדה שומרת בכפתור ״ייצוא המסד לקובץ״: פקודת CREATE TABLE לכל טבלה, ופקודת INSERT לכל שורה.',
  'קובץ SQL פותחים מתוך כלי ה-SQL, לא בלחיצה כפולה. ומריצים אותו פעם אחת: בהרצה שנייה המסד יענה שהטבלה כבר קיימת.')
GL_LESSON = ['groupby', 'having', 'subquery', 'junc', 'fk', 'erd', 'assume', 'join', 'talias', 'leftjoin', 'fanout', 'control', 'ddl', 'dml', 'script', 'dict']
W = WEEK()
_AP = os.path.join(H, '..', '..', '..', 'private', 'amuta_solution.sql')
AMUTA_DB = open(_AP, encoding='utf8').read() if os.path.exists(_AP) else None
_OK = lambda t: f'<div class="dmsg">✔ {TX(t)}</div>'
exec(R('acts_l5.py'))


# ------------------------------------------------------------------ the activations (as in meeting 4, content_l4e.py)
def ROUTE(n0=0, v=False):
    """The four beats of every activation."""
    b = [('🤔', 'חוזים', 'כמה שורות יחזרו?'), ('▶️', 'מריצים', 'כמו שהשאילתה נפתחת'), ('✏️', 'משנים דבר אחד', 'מספר, מילה או סימן'), ('💬', 'מסבירים', 'מה השתנה, ולמה')]
    if v:
        return '<div class="eroute v">' + ''.join(ST(n0 + i, f'<span class="re">{e}</span><div><b>{TX(t)}</b><p>{TX(x)}</p></div>', cls='rrow') for i, (e, t, x) in enumerate(b)) + '</div>'
    return '<div class="eroute">' + ''.join(f'<span>{e} {TX(t)}</span>' for e, t, _ in b) + '</div>'


def QR(sql):
    """The rows of a query on the fictional week, as the slides show them."""
    c = _sq3.connect(':memory:'); c.executescript(W)
    def nv(v):
        if v is None: return 'NULL'
        if isinstance(v, float) and v.is_integer(): return str(int(v))
        return str(v)
    return [[nv(v) for v in r] for r in c.execute(sql).fetchall()]


def CODEB(sql, sm=False):
    """A query as a code block: a pre in the deck, the summary's own code lines in the PDF."""
    if MODE == 'pdf':
        return '<div class="sqlb"><code dir="ltr">' + '<br>'.join(_sqlhl(x) for x in sql.split('\n')) + '</code></div>'
    return f'<pre class="envcode{" sm" if sm else ""}" dir="ltr">' + '\n'.join(_sqlhl(x) for x in sql.split('\n')) + '</pre>'


def RUN(aid):
    """An activation slide: the query that opens, two or three specific actions, and a button that opens the real database over the slide."""
    a = ACT5[aid]
    sid, h = 'r-' + aid.lower(), 'הפעלה במסד: ' + a['title']
    big = len(a['open'].split('\n')) > 4
    code = CODEB(a['open'], big)
    if MODE == 'pdf':
        S(sid, a['title'], h, f'<p><b>למה:</b> {TX(a["why"])} <b>לפני שמריצים:</b> {TX(a["predict"])}</p>{code}<ol class="steps">'
          + ''.join(f'<li>{TX(s["do"])} <b>מה רואים:</b> {TX(s["seen"])}</li>' for s in a['steps']) + '</ol>'
          + f'<div class="band ans"><b>השורה התחתונה:</b> {TX(a["done"])}</div><p>במעבדה: הפעלה <bdi dir="ltr">{aid}</bdi>, במסלול ״הפעלות מפגש 5״.</p>')
        return
    NACT[0] += 1
    steps = ''.join(f'<div class="estep"><span class="eno">{i + 1}</span><div><b>{TX(s["do"])}</b>' + ST(i + 1, '👁 ' + TX(s['seen']), cls='eseen') + '</div></div>'
                    for i, s in enumerate(a['steps']))
    left = (f'<div class="card envq"><b class="ct">🏪 {TX(a["why"])}</b>{code}'
            f'<button class="abtn envgo" data-src="{LAB}?m={aid}&amp;embed=1">🧪 פותחים את סביבת העבודה</button>'
            f'<p class="envme">במחשב שלכם: <a href="{LAB}?m={aid}" target="_blank" rel="noopener">מעבדת SQL, הפעלה <bdi dir="ltr">{aid}</bdi></a></p>{"" if big else ROUTE()}</div>')
    right = (f'<div class="epred"><b>🤔 לפני שמריצים:</b> {TX(a["predict"])}</div><div class="esteps">{steps}</div>'
             + ST(len(a['steps']) + 1, f'<b>השורה התחתונה:</b> {TX(a["done"])}', cls='band ans'))
    S(sid, a['title'], h, f'<div class="envs{" big" if big else ""}">{left}<div class="envr">{right}</div></div>', kick=KICK('🧪 הפעלה ' + aid), cls='envsl')


for _f in 'abcdef':
    exec(R(f'content_l5{_f}.py'))

# the practice slides are numbered in the order they appear
_k = 0
for _s in SL:
    if _s['id'].startswith('q-') and _s['id'] not in ('q-open', 'q-open2', 'q-home'):
        _k += 1
        _s['h'] = re.sub(r'^תרגיל \d+', f'תרגיל {_k}', _s['h']); _s['title'] = re.sub(r'^תרגיל \d+', f'תרגיל {_k}', _s['title'])

for _s in SL:
    if _s['id'] in AMUTA:
        _s['cls'] = (_s['cls'] + ' amuta').strip()
        _s['kick'] = '🛋️ מגרש האימון: עמותת ״יד שנייה״ · ' + (_s['kick'] or '')
