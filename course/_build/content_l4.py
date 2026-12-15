# Meeting 4 as taught on 14.12.2026: first the rest of the meeting 3 deck (from the junction table in SQL: parts 1 to 3,
# content_l4m1..m3.py, the slides of meeting 3), then the meeting 4 deck to slide 55 (r-g11, AVG, MIN and MAX: parts 4 to 6).
# Grouping, joins, the decision and their practice moved to meeting 5 (content_l5*.py). Kit frozen in frozen/l4.
LMETA = dict(date='14.12.2026', draft=False, title='מהמודל המלא לשאלות של מנהל',
             h1=('מהמודל המלא', 'לשאלות של מנהל'),
             sub='משלימים את המודל של הביסטרו: טבלת הקישור ב-SQL, התרשים המלא, הפקודות שמשנות ותיק מודל הנתונים. ואז שואלים את המסד, המלא בשבוע של הזמנות, את השאלות של אולאף: מסננים, ממיינים ומסכמים.',
             cover='טבלת הקישור ב-SQL והחשבונית בשאילתה; התרשים המלא ומסלול לכל דרישה; פקודות שמשנות, הסקריפט המלא, מילון נתונים ותיק המודל; שאילתה ותוצאה, DISTINCT, WHERE, LIKE ו-BETWEEN, ערך חסר, מיון והגבלה; COUNT, SUM, AVG, MIN ו-MAX.',
             next_h='לקבץ, לחבר טבלאות ולהחליט',
             next_t='במפגש 5 ממשיכים מאותה נקודה: מקבצים לערימות, מחברים טבלאות בלי לטעות, ובסוף: באיזו משמרת חוזרות יותר מנות.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל פקודה וכל שאילתה עם התוצאה שלה, ההפעלות במסד, הפעילויות עם התשובות, דפי עזר ורשימת בדיקה, תרגילים מסכמים עם פתרונות בסוף, ומילון המושגים.'
SUMMARY_FIGS = {'f-join': 'השאילתה שבונה את החשבונית: הטבלאות, השורות שהתאימו, והתוצאה.', 'g-erd': 'התרשים המלא של ביסטרו אולאף.',
                'a-wow': 'המסע של השאלות: משאלה של מנהל, דרך שאילתה ובדיקה, אל החלטה.'}
LAB = '../../lab/'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


def LABGO(missions, n=0, title='עכשיו במעבדה'):
    """Cards that open the lab on a mission. missions: (id, title, line)."""
    cards = ''.join(f'<div class="labgo"><span class="le">🧪</span><div><b>{TX(mid + ". " + t)}</b><p>{TX(x)}</p></div><a class="abtn" href="{LAB}?m={mid}" target="_blank" rel="noopener">פותחים ←</a></div>' for mid, t, x in missions)
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(mid + ". " + t)}:</b> {TX(x)}</li>' for mid, t, x in missions) + '</ul>'
    return ST(n, f'<div class="labs">{cards}</div>') if n else f'<div class="labs">{cards}</div>'


THREAD_L = ['טבלת הקישור', 'התרשים המלא', 'פקודות ותיק', 'השבוע במסד', 'לסנן ולמיין', 'לסכם']
SART.update({'b-sort': '🔎', 'f-sorta': '🧾', 'h-events': '⚡'})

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
GL_LESSON = ['junc', 'fk', 'pk', 'erd', 'assume', 'ddl', 'dml', 'script', 'dict', 'sql', 'query', 'resultset', 'where', 'distinct', 'like', 'between', 'null', 'orderby', 'agg', 'alias']   # grouping and joins come in meeting 5
W = WEEK()
# the charity for the practice blocks: the full schema stays private (it answers the take-home of meeting 3); only query results are shown
_AP = os.path.join(H, '..', '..', '..', 'private', 'amuta_solution.sql')
AMUTA_DB = open(_AP, encoding='utf8').read() if os.path.exists(_AP) else None
_OK = lambda t: f'<div class="dmsg">✔ {TX(t)}</div>'
exec(R('acts_l4.py'))
# parts 1 to 3: the slides of meeting 3, laid out as they were taught (the drag result in the side column)
_DRAG3 = DRAG
def DRAG(*a, **k):
    k.setdefault('res_left', False)
    return _DRAG3(*a, **k)
for _f in ('m1', 'm2', 'm3'):
    exec(R(f'content_l4{_f}.py'))
DRAG = _DRAG3
for _f in 'abce':
    exec(R(f'content_l4{_f}.py'))
exec(R('content_l4p.py'))
# the new slides of the second round go into their parts (content_l4e.PLACE)
for _sid, _after in PLACE:
    _i = next(k for k, x in enumerate(SL) if x['id'] == _sid); _s = SL.pop(_i)
    _j = next(k for k, x in enumerate(SL) if x['id'] == _after)
    _s['part'] = SL[_j]['part']; SL.insert(_j + 1, _s)

for _s in SL:
    if _s['id'] in AMUTA:
        _s['cls'] = (_s['cls'] + ' amuta').strip()
        _s['kick'] = '🛋️ מגרש האימון: עמותת ״יד שנייה״ · ' + (_s['kick'] or '')
