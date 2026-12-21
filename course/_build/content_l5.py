# Meeting 5. What meeting 4 did not reach (it stopped after AVG, MIN and MAX on 14.12.2026), in the order the topics need each other.
# Opening: the journey map and Olaf's board (7 of 10 questions answered in meeting 4). Six parts: grouping; joining along the paths of
# the full diagram of meeting 4; checking the number (LEFT JOIN, fan-out, control total); the decision; from the board to a screen
# (user story, acceptance test, traceability); all or nothing (transactions). Parts 5 and 6 pulled forward from meeting 6 (15.12.2026).
# Every slide that moved keeps its id; activations are track H in the lab (acts_l5.py).
import sqlite3 as _sq3
LMETA = dict(date='21.12.2026', draft=False, title='לקבץ, לחבר, לבדוק ולהפוך למסך',
             h1=('לקבץ, לחבר ולבדוק,', 'ולהפוך למסך'),
             sub='ממשיכים מאיפה שמפגש 4 נעצר: מקבצים שורות לערימות, מחברים טבלאות לפי המסלולים בתרשים, בודקים שהמספר שלם, ומחליטים. אחר כך הלוח של אולאף הופך למסך: סיפור משתמש, תנאי קבלה, בדיקת קבלה ועקיבות. ובסוף: הזמנה נשמרת כולה, או לא נשמרת בכלל.',
             cover='קיבוץ, סינון קבוצות ושאילתה בתוך שאילתה; צירוף טבלאות לפי המסלול בתרשים; צירוף ששומר שורות, שורות שמוכפלות, סכום בקרה ושני מקרים מהעולם; שיעור המנות שחזרו והמשפט למנהל; סיפור משתמש, תנאי קבלה בהינתן, כאשר, אז, בדיקת קבלה וטבלת עקיבות; עסקה עם BEGIN, COMMIT ו-ROLLBACK.',
             next_h='מדרישה לתוכנית עבודה',
             next_t='במפגש 6 המסך של אולאף הופך לתוכנית עבודה: מפרקים אותו למשימות, מחליטים מה נכנס לגרסה הראשונה ומה מחכה, ובודקים בדיקות קבלה שעוזר AI כתב.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל שאילתה עם התוצאה שלה, ההפעלות במסד, הפעילויות עם התשובות, דף עזר ורשימת בדיקה, תרגילים מסכמים עם פתרונות בסוף, ומילון המושגים.'
SUMMARY_FIGS = {'a-wow': 'המסע של היום: שש תחנות, ולולאה שחוזרת לתקן כשהבדיקה נכשלת.', 'c-group': 'קיבוץ: 16 ההזמנות מתחלקות לערימות, וכל ערימה הופכת לשורה אחת.', 'd-left': 'צירוף ששומר שורות: מאיה נעלמת ב-JOIN, וחוזרת ב-LEFT JOIN עם 0.',
                'd-fan': 'שורות שמוכפלות בשקט: שתי הזמנות של דנה הופכות לחמש שורות.', 'f-chain': 'עקיבות: מהסיפור, לתנאי הקבלה, לטבלאות, לשאילתה, לאריח ולבדיקה.', 'g-half': 'בלי עסקה: הזמנה שנשמרה חצי.'}
LAB = '../../lab/'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


def LABGO(missions, n=0, title='עכשיו במעבדה'):
    """Cards that open the lab on a mission. missions: (id, title, line)."""
    cards = ''.join(f'<div class="labgo"><span class="le">🧪</span><div><b>{TX(mid + ". " + t)}</b><p>{TX(x)}</p></div><a class="abtn" href="{LAB}?m={mid}" target="_blank" rel="noopener">פותחים במעבדה ←</a></div>' for mid, t, x in missions)
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(mid + ". " + t)}:</b> {TX(x)}</li>' for mid, t, x in missions) + '</ul>'
    return ST(n, f'<div class="labs rows">{cards}</div>') if n else f'<div class="labs rows">{cards}</div>'


THREAD_L = ['לקבץ', 'לחבר טבלאות', 'לבדוק', 'להחליט', 'מהלוח למסך', 'שלם או כלום']
SART.update({'q-s5': '🧭'})

AMUTA = set()


def AM(*ids):
    AMUTA.update(ids)


exec(R('content_bistro.py'))
exec(R('content_g2.py'))
exec(R('content_g4.py'))
exec(R('content_g5.py'))
GL_LESSON = ['groupby', 'having', 'subquery', 'fk', 'join', 'talias', 'leftjoin', 'fanout', 'control', 'story', 'accept', 'gwt', 'acctest', 'trace', 'orphan', 'tx', 'commit', 'rollback']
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


for _f in 'abcdefz':
    exec(R(f'content_l5{_f}.py'))

# the production line (c-pipe) shows the order before the class is asked to order the clauses (c-ord), pedagogy review 21.12.2026
_ix = {x['id']: i for i, x in enumerate(SL)}
if 'c-pipe' in _ix and 'c-ord' in _ix and _ix['c-pipe'] > _ix['c-ord']:
    SL.insert(_ix['c-ord'], SL.pop(_ix['c-pipe']))

# the practice slides are numbered in the order they appear
_k = 0
for _s in SL:
    if _s['id'].startswith('q-') and _s['id'] not in ('q-open', 'q-home'):
        _k += 1
        _s['h'] = re.sub(r'^תרגיל \d+', f'תרגיל {_k}', _s['h']); _s['title'] = re.sub(r'^תרגיל \d+', f'תרגיל {_k}', _s['title'])

for _s in SL:
    if _s['id'] in AMUTA:
        _s['cls'] = (_s['cls'] + ' amuta').strip()
        _s['kick'] = '🛋️ מגרש האימון: עמותת ״יד שנייה״ · ' + (_s['kick'] or '')

# Reading order (Shay, 21.12.2026): a run of SQL inside Hebrew text, such as COUNT(*) or SUM(returned), is isolated left to right,
# so the asterisk and the brackets never jump to the other side. Runs already in <bdi>, <code> or <pre> are left as they are.
_RUN = re.compile(r"[A-Za-z_][A-Za-z0-9_.*()\s=<>!+\-/,'%]*[A-Za-z0-9_)*]")
_SKIP = ('bdi', 'code', 'pre', 'script', 'style', 'textarea')


def LTRFIX(html):
    if not isinstance(html, str) or '(' not in html and '*' not in html:
        return html
    out, depth = [], 0
    for part in re.split(r'(<[^>]+>)', html):
        if part.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', part)
            if m and m.group(2).lower() in _SKIP and not part.endswith('/>'):
                depth += -1 if m.group(1) else 1
            out.append(part)
        elif depth or not part:
            out.append(part)
        else:
            out.append(_RUN.sub(lambda m: f'<bdi class="en" dir="ltr">{m.group(0)}</bdi>' if ('(' in m.group(0) or '*' in m.group(0)) else m.group(0), part))
    return ''.join(out)


for _s in SL:
    for _k in ('body', 'h', 'q', 'note'):
        if _s.get(_k):
            _s[_k] = LTRFIX(_s[_k])
    if _s.get('learn'):
        _s['learn'] = [LTRFIX(x) for x in _s['learn']]
