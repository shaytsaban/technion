# Meeting 3. Part 1: a slow review of the technical end of meeting 2, with drag activities. Part 2: the SQL lab.
# Parts 3 to 5: the order lines table, the full diagram, SQL and the deliverable (moved from meeting 2, not reached in class on 30.11.2026).
LMETA = dict(date='7.12.2026', draft=True, title='מהתרשים למסד עובד',
             h1=('מהתרשים', 'למסד עובד'),
             sub='חוזרים לאט על סוגי הנתונים, הכללים, המפתחות והקשרים, ומתרגלים אותם בגרירה. פותחים מעבדת SQL אמיתית בדפדפן, בונים את טבלת שורות ההזמנה ואת התרשים המלא, ומריצים את הפקודות בעצמנו.',
             cover='חזרה הדרגתית על סוגי נתונים, CREATE TABLE, אילוצים, INSERT, מזהה ראשי, מפתח זר וקשרים; מעבדת SQL: טעינה, הדבקה וקבצים; טבלת שורות ההזמנה; התרשים המלא; פקודות SQL ותיק מודל הנתונים.',
             next_h='לשאול את הנתונים',
             next_t='במפגש 4 שואלים את המסד שאלות של מנהל: סינון, מיון, סיכום וקיבוץ, וצירוף טבלאות בלי טעויות. כל שאילתה נקראת קליק אחר קליק, ורצה במעבדה.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל פקודה עם התוצאה שלה, הפעילויות עם התשובות, מדריך למעבדת ה-SQL, דף עזר לפקודות, תרגילים מסכמים עם פתרונות בסוף, ומילון המושגים.'
SUMMARY_FIGS = {'l-tour': 'מעבדת ה-SQL: מסלולים ומשימות, עורך, תוצאה ועץ הטבלאות.', 'f-join': 'השאילתה שבונה את החשבונית: הטבלאות, השורות שהתאימו, והתוצאה.', 'g-erd': 'התרשים המלא של ביסטרו אולאף.'}
LAB = '../../lab/'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


def LABGO(missions, n=0, title='עכשיו במעבדה'):
    """Cards that open the lab on a mission. missions: (id, title, line)."""
    cards = ''.join(f'<div class="labgo"><span class="le">🧪</span><div><b>{TX(mid + ". " + t)}</b><p>{TX(x)}</p></div><a class="abtn" href="{LAB}?m={mid}" target="_blank" rel="noopener">פותחים ←</a></div>' for mid, t, x in missions)
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(mid + ". " + t)}:</b> {TX(x)}</li>' for mid, t, x in missions) + '</ul>'
    return ST(n, f'<div class="labs">{cards}</div>') if n else f'<div class="labs">{cards}</div>'


THREAD_L = ['חוזרים לאט', 'מעבדת SQL', 'שורות ההזמנה', 'התרשים המלא', 'SQL והתוצר']
SART.update({'f-sorta': '🧾', 'h-events': '⚡'})

AMUTA = set()


def AM(*ids):
    AMUTA.update(ids)


exec(R('content_bistro.py'))
exec(R('content_g2.py'))
T('script', 'סקריפט SQL (קובץ SQL)', 'SQL Script', 'קובץ טקסט רגיל, עם הסיומת .sql, ובו פקודות SQL אחת אחרי השנייה. מריצים אותו בכלי SQL, והוא בונה מסד או משנה אותו.',
  'קובץ המכיל רצף של פקודות SQL, המורצות לפי הסדר מול מסד נתונים, לשם הקמה, שינוי או טעינה של נתונים.',
  'הקובץ שהמעבדה שומרת בכפתור ״ייצוא המסד לקובץ״: פקודת CREATE TABLE לכל טבלה, ופקודת INSERT לכל שורה.',
  'קובץ SQL פותחים מתוך כלי ה-SQL, לא בלחיצה כפולה. ומריצים אותו פעם אחת: בהרצה שנייה המסד יענה שהטבלה כבר קיימת.')
GL_LESSON = ['schema', 'dtype', 'constr', 'pk', 'fk', 'refint', 'rel', 'crow', 'script', 'junc', 'erd', 'assume', 'dict', 'sql', 'ddl', 'dml', 'join']
for _f in 'abcd':
    exec(R(f'content_l3{_f}.py'))

for _s in SL:
    if _s['id'] in AMUTA:
        _s['cls'] = (_s['cls'] + ' amuta').strip()
        _s['kick'] = '🛋️ מגרש האימון: עמותת ״יד שנייה״ · ' + (_s['kick'] or '')
