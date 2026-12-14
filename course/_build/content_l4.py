# Meeting 4. Asking the database: the week in the database, filter and sort, summarise.
# Taught on 14.12.2026 to slide 55 (r-g11, AVG, MIN and MAX). Grouping, joins, the decision and the closing practice moved to meeting 5 (content_l5*.py).
# Continues from the end of meeting 3 (z-next promised: how many pastas were sold, the error rate per shift, which waiter needs training).
LMETA = dict(date='14.12.2026', draft=False, title='לשאול את הנתונים ולחבר טבלאות',
             h1=('לשאול את הנתונים', 'ולחבר טבלאות'),
             sub='המסד של הביסטרו מלא בשבוע של הזמנות. היום שואלים אותו את השאלות של אולאף: מסננים, ממיינים, מסכמים, מקבצים ומחברים טבלאות, ובודקים שהמספר נכון לפני שמחליטים לפיו.',
             cover='שאילתה ותוצאה; בחירת עמודות, DISTINCT, סינון במילת WHERE, LIKE ו-BETWEEN, ערך חסר, מיון והגבלה; פונקציות סיכום: COUNT, SUM, AVG, MIN ו-MAX.',
             next_h='מהמודל המלא להחלטה',
             next_t='במפגש 5 ממשיכים מאותה נקודה: מקבצים לערימות, מגדירים את טבלת הקישור ב-SQL, משרטטים את התרשים המלא, ומחברים טבלאות בלי לטעות. ובסוף: באיזו משמרת חוזרות יותר מנות.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל שאילתה עם התוצאה שלה, לפי הסדר שבו המסד קורא אותה, ההפעלות במסד, הפעילויות עם התשובות, ומילון המושגים.'
SUMMARY_FIGS = {'a-wow': 'המסע של היום: משאלה של מנהל, דרך שאילתה ובדיקה, אל החלטה.'}
LAB = '../../lab/'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


def LABGO(missions, n=0, title='עכשיו במעבדה'):
    """Cards that open the lab on a mission. missions: (id, title, line)."""
    cards = ''.join(f'<div class="labgo"><span class="le">🧪</span><div><b>{TX(mid + ". " + t)}</b><p>{TX(x)}</p></div><a class="abtn" href="{LAB}?m={mid}" target="_blank" rel="noopener">פותחים ←</a></div>' for mid, t, x in missions)
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(mid + ". " + t)}:</b> {TX(x)}</li>' for mid, t, x in missions) + '</ul>'
    return ST(n, f'<div class="labs">{cards}</div>') if n else f'<div class="labs">{cards}</div>'


# the road map as shown in class (5 parts); class stopped in part 3, and the rest moved to meeting 5
THREAD_FULL = ['השבוע במסד', 'לסנן ולמיין', 'לסכם ולקבץ', 'לחבר טבלאות', 'מהשאילתה להחלטה']
THREAD_L = THREAD_FULL[:3]
SART.update({'b-sort': '🔎', 'q-5': '🧭'})

AMUTA = set()


def AM(*ids):
    AMUTA.update(ids)


exec(R('content_bistro.py'))
exec(R('content_g2.py'))
exec(R('content_g4.py'))
GL_LESSON = ['sql', 'dml', 'query', 'resultset', 'where', 'distinct', 'like', 'between', 'null', 'orderby', 'agg', 'alias', 'fk', 'pk']   # grouping and joins come in meeting 5
W = WEEK()
# the charity for the practice blocks: the full schema stays private (it answers the take-home of meeting 3); only query results are shown
_AP = os.path.join(H, '..', '..', '..', 'private', 'amuta_solution.sql')
AMUTA_DB = open(_AP, encoding='utf8').read() if os.path.exists(_AP) else None
exec(R('acts_l4.py'))
for _f in 'abce':
    exec(R(f'content_l4{_f}.py'))
# the new slides of the second round go into their parts (content_l4e.PLACE)
for _sid, _after in PLACE:
    _i = next(k for k, x in enumerate(SL) if x['id'] == _sid); _s = SL.pop(_i)
    _j = next(k for k, x in enumerate(SL) if x['id'] == _after)
    _s['part'] = SL[_j]['part']; SL.insert(_j + 1, _s)

for _s in SL:
    if _s['id'] in AMUTA:
        _s['cls'] = (_s['cls'] + ' amuta').strip()
        _s['kick'] = '🛋️ מגרש האימון: עמותת ״יד שנייה״ · ' + (_s['kick'] or '')
