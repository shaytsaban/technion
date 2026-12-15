# Meeting 4, second round (14.12.2026): learning goals, the activation routine, more content
# (DISTINCT, LIKE, BETWEEN, subquery, table alias, checking a query written by an AI assistant)
# and short activations in the real database (lab track G, acts_l4.py). PLACE puts every slide in its part.
# Taught on 14.12.2026, after the rest of the meeting 3 deck, to slide 55 of this deck (r-g11). The subquery, the table alias, the AI query and activations 12 to 18 moved to meeting 5.
import sqlite3 as _sq3

# where every new slide goes: (slide, the slide it follows). Applied in order.
PLACE = [('a-goals', 'a-wow'), ('a-how', 'a-first'), ('r-g1', 'a-how'),
         ('b-distinct', 'b-cols'), ('r-g2', 'b-distinct'), ('r-g3', 'b-where'), ('r-g4', 'b-quote'), ('b-like', 'r-g4'), ('r-g5', 'b-like'),
         ('r-g6', 'b-or'), ('b-between', 'b-d2'), ('r-g7', 'b-between'), ('r-g8', 'b-isnull'), ('r-g9', 'b-top'),
         ('r-g10', 'c-trap1'), ('r-g11', 'c-d1')]
_PL = dict(PLACE)


def AT(sid):
    """The part of a new slide: the part of the slide it follows."""
    a = _PL[sid]
    while a in _PL: a = _PL[a]
    CUR[0] = next(x['part'] for x in SL if x['id'] == a)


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
    a = ACT4[aid]
    sid, h = 'r-' + aid.lower(), 'הפעלה במסד: ' + a['title']
    AT(sid)
    big = len(a['open'].split('\n')) > 4
    code = CODEB(a['open'], big)
    if MODE == 'pdf':
        S(sid, a['title'], h, f'<p><b>למה:</b> {TX(a["why"])} <b>לפני שמריצים:</b> {TX(a["predict"])}</p>{code}<ol class="steps">'
          + ''.join(f'<li>{TX(s["do"])} <b>מה רואים:</b> {TX(s["seen"])}</li>' for s in a['steps']) + '</ol>'
          + f'<div class="band ans"><b>השורה התחתונה:</b> {TX(a["done"])}</div><p>במעבדה: הפעלה <bdi dir="ltr">{aid}</bdi>, במסלול ״הפעלות מפגש 4״.</p>')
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


# ------------------------------------------------------------------ part 1: goals and the routine
AT('a-goals')
SS('a-goals', 'שאלות למסד: מה תדעו לעשות',
   ROW(CARD('<b class="ct">🎯 בסוף המפגש תדעו</b>' + UL(['לקרוא כל שאילתה לפי הסדר שבו המסד קורא אותה.',
                                                      'לשלוף רק את מה שהמנהל צריך: WHERE, LIKE, BETWEEN, DISTINCT ו-ORDER BY.',
                                                      'להפוך הרבה שורות למספר: COUNT, SUM, AVG, MIN ו-MAX.',
                                                      'במפגש 5: לקבץ, לחבר שתיים ושלוש טבלאות, ולתפוס מספר שגוי בסכום בקרה.',
                                                      'במפגש 5: לבדוק שאילתה שכתב עוזר AI, ולהפוך תוצאה למשפט למנהל.'], 1)),
       CARD('<b class="ct">🛠️ איך עובדים היום: כל נושא עובר ארבע תחנות</b>' + '<div class="eroute v">' + ''.join(ST(6 + i, f'<span class="re">{e}</span><div><b>{t}</b><p>{x}</p></div>', cls='rrow') for i, (e, t, x) in enumerate(
           [('👀', 'רואים', 'במסד, קליק אחר קליק'), ('🧩', 'גוררים', 'ומשלימים שאילתה'), ('🧪', 'מפעילים', 'בעצמכם, במסד אמיתי'), ('📝', 'מתרגלים', 'על העמותה ובמעבדה')])) + '</div>'), cls='g55'),
   kick='המטרות של חלקים 4 עד 6')

AT('a-how')
SS('a-how', 'הפעלה במסד: ככה זה עובד',
   ROW('<div>' + PIC('🧪', 'סביבת עבודה אמיתית', 'הכפתור פותח מסד SQLite אמיתי, עם השבוע של הביסטרו, מעל השקף. מה שתשנו נשאר אצלכם בלבד.', 1) +
       CT('💻 במחשב שלכם', 'באתר הקורס, בכרטיס של מפגש 4: ״הפעלות במסד״. או במעבדת SQL, במסלול ״הפעלות מפגש 4״. כל הפעלה מסומנת באות G ומספר.', 2) + '</div>',
       '<div>' + CARD('<b class="ct">ארבעה צעדים בכל הפעלה</b>' + ROUTE(3, True)) +
       BAND('tip', 'שניים או שלושה צעדים, דקה או שתיים. הצעד הבא נפתח רק כשהתוצאה נכונה. נתקעתם? ״👀 הראו לי את הצעד״.', 7) + '</div>', cls='g55'),
   kick='לפני ההפעלה הראשונה')

# ------------------------------------------------------------------ part 2: DISTINCT, LIKE, BETWEEN
_T16 = QR('SELECT table_no FROM orders')
AT('b-distinct')
DBTOOL('b-distinct', 'בלי כפילויות: DISTINCT', 'באילו שולחנות ישבו השבוע?',
       'אולאף שוקל לסדר מחדש את האולם. הוא שואל באילו שולחנות ישבו השבוע, ולא כמה פעמים.',
       ['`SELECT table_no FROM orders`: שורה לכל הזמנה. 16 שורות, ואותם שולחנות שוב ושוב.',
        '[[distinct|DISTINCT]], ״שונים״: מוחק מהתוצאה שורות שחוזרות על עצמן. כל ערך נשאר פעם אחת.',
        'מריצים: ארבעה שולחנות. הטבלה עצמה לא השתנתה.'],
       [dict(lines=[(1, 'SELECT table_no'), (1, 'FROM orders;')], run=1, he='16 שורות, עם חזרות.', rows=_T16),
        dict(lines=[(2, 'SELECT DISTINCT table_no'), (2, 'FROM orders;')], run=3, he='ארבע שורות.', rows=QR('SELECT DISTINCT table_no FROM orders'))],
       'ארבעה שולחנות: 6, 4, 2 ו-9. **DISTINCT עובד על התוצאה, לא על הטבלה.**',
       setup=W, tables=[('תוצאה', ['table_no'], QR('SELECT DISTINCT table_no FROM orders'), {'hide': [0, 1, 2, 3], 3: {'show': [0, 1, 2, 3]}}, {'sub': 'מה שחזר'})],
       grid='minmax(0,1fr) minmax(0,1.1fr)')

AT('b-like')
DBTOOL('b-like', 'חיפוש בתוך טקסט: LIKE', 'כל ההערות על בצל, בכל ניסוח',
       'הטבח רוצה כל הערה שקשורה לבצל: ״בלי בצל״, ״בצל בצד״, ״מעט בצל״. סימן שוויון ימצא רק ניסוח אחד.',
       ["`=` מחפש התאמה מלאה. `note = 'בצל'` לא ימצא ״בלי בצל״.",
        '[[like|LIKE]] מחפש תבנית. הסימן `%` פירושו ״כל רצף של תווים, גם ריק״.',
        "`'%בצל%'`: ״בצל״ מופיע איפשהו בהערה. מריצים: שתי הערות.",
        "`'בלי%'`: ההערה מתחילה ב״בלי״. מריצים: ארבע הערות."],
       [dict(lines=[(3, 'SELECT order_id, note'), (3, 'FROM order_items'), (3, "WHERE note LIKE '%בצל%';")], run=3, he='שתי שורות.', rows=QR("SELECT order_id, note FROM order_items WHERE note LIKE '%בצל%'")),
        dict(lines=[(4, 'SELECT order_id, note FROM order_items'), (4, "WHERE note LIKE 'בלי%';")], run=4, he='ארבע שורות.', rows=QR("SELECT order_id, note FROM order_items WHERE note LIKE 'בלי%'"))],
       'LIKE עם `%` מוצא תבנית, לא ערך מדויק. **בעולם האמיתי:** תיבת החיפוש באפליקציה היא בדרך כלל LIKE.',
       setup=W, tables=[('תוצאה', ['order_id', 'note'], QR("SELECT order_id, note FROM order_items WHERE note LIKE 'בלי%'"), {'hide': [0, 1, 2, 3], 3: {'show': [0, 3]}, 4: {'show': [0, 1, 2, 3]}}, {'sub': 'מה שחזר'})],
       grid='minmax(0,1fr) minmax(0,1.2fr)')

AT('b-between')
DBTOOL('b-between', 'טווח: BETWEEN', 'מנות במחיר בינוני, בין 40 ל-70 ש״ח',
       'אולאף בונה תפריט צהריים במחיר בינוני: מנות שעולות בין 40 ל-70 ש״ח.',
       ['[[between|BETWEEN]], ״בין״: `price BETWEEN 40 AND 70`. **שני הקצוות בפנים:** מנה של 40, או של 70, עוברת.',
        'זה קיצור של שני תנאים: `price >= 40 AND price <= 70`.',
        'מריצים: פסטה 62, סלט 44 וכרובית 48.'],
       [dict(lines=[(1, 'SELECT name, price'), (1, 'FROM dishes'), (1, 'WHERE price BETWEEN 40 AND 70;')], run=3, he='שלוש שורות.', rows=QR('SELECT name, price FROM dishes WHERE price BETWEEN 40 AND 70'))],
       'שלוש מנות. **BETWEEN כולל את שני הקצוות,** ותמיד כותבים קודם את הקטן: `BETWEEN 70 AND 40` מחזיר אפס שורות, בלי שגיאה.',
       setup=W, tables=[('תוצאה', ['name', 'price'], QR('SELECT name, price FROM dishes WHERE price BETWEEN 40 AND 70'), {'hide': [0, 1, 2], 3: {'show': [0, 1, 2]}}, {'sub': 'מה שחזר'})],
       grid='minmax(0,1.1fr) minmax(0,1fr)')

for _a in ACTS4:
    RUN(_a['id'])
