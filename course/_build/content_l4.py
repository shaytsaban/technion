# Meeting 4. Asking the database: filter and sort, summarise and group, join without mistakes, and from the query to the decision.
# Continues from the end of meeting 3 (z-next promised: how many pastas were sold, the error rate per shift, which waiter needs training).
LMETA = dict(date='14.12.2026', draft=True, title='לשאול את הנתונים ולחבר טבלאות',
             h1=('לשאול את הנתונים', 'ולחבר טבלאות'),
             sub='המסד של הביסטרו מלא בשבוע של הזמנות. היום שואלים אותו את השאלות של אולאף: מסננים, ממיינים, מסכמים, מקבצים ומחברים טבלאות, ובודקים שהמספר נכון לפני שמחליטים לפיו.',
             cover='שאילתה ותוצאה; בחירת עמודות, סינון במילת WHERE, ערך חסר ומיון; פונקציות סיכום, קיבוץ וסינון קבוצות; צירוף טבלאות, צירוף שומר שורות ושורות שמוכפלות בשקט; סכום בקרה, רשימת בדיקה לשאילתה, והחלטה של אולאף.',
             next_h='מדרישה למערכת',
             next_t='במפגש 5 מחברים את כל מה שבנינו לשרשרת אחת: מסיפור משתמש, לטבלה, לשאילתה, למסך ולבדיקה. ורואים מה קורה כשחוליה אחת חסרה.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל שאילתה עם התוצאה שלה, לפי הסדר שבו המסד קורא אותה, הפעילויות עם התשובות, דף עזר לשאילתות, רשימת בדיקה, תרגילים מסכמים עם פתרונות בסוף, ומילון המושגים.'
SUMMARY_FIGS = {'a-wow': 'המסע של היום: משאלה של מנהל, דרך שאילתה ובדיקה, אל החלטה.', 'c-group': 'קיבוץ: השורות מתחלקות לערימות, וכל ערימה הופכת לשורה אחת.', 'd-fan': 'שורות שמוכפלות בשקט: הספירה קופצת בלי שום הודעת שגיאה.'}
LAB = '../../lab/'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


def LABGO(missions, n=0, title='עכשיו במעבדה'):
    """Cards that open the lab on a mission. missions: (id, title, line)."""
    cards = ''.join(f'<div class="labgo"><span class="le">🧪</span><div><b>{TX(mid + ". " + t)}</b><p>{TX(x)}</p></div><a class="abtn" href="{LAB}?m={mid}" target="_blank" rel="noopener">פותחים ←</a></div>' for mid, t, x in missions)
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(mid + ". " + t)}:</b> {TX(x)}</li>' for mid, t, x in missions) + '</ul>'
    return ST(n, f'<div class="labs">{cards}</div>') if n else f'<div class="labs">{cards}</div>'


THREAD_L = ['השבוע במסד', 'לסנן ולמיין', 'לסכם ולקבץ', 'לחבר טבלאות', 'מהשאילתה להחלטה']
SART.update({'b-sort': '🔎', 'q-5': '🧭'})

AMUTA = set()


def AM(*ids):
    AMUTA.update(ids)


exec(R('content_bistro.py'))
exec(R('content_g2.py'))
exec(R('content_g4.py'))
GL_LESSON = ['sql', 'dml', 'query', 'resultset', 'where', 'distinct', 'like', 'between', 'null', 'orderby', 'agg', 'alias', 'groupby', 'having', 'subquery', 'join', 'talias', 'leftjoin', 'fanout', 'control', 'fk', 'pk']
W = WEEK()
# the charity for the practice blocks: the full schema stays private (it answers the take-home of meeting 3); only query results are shown
_AP = os.path.join(H, '..', '..', '..', 'private', 'amuta_solution.sql')
AMUTA_DB = open(_AP, encoding='utf8').read() if os.path.exists(_AP) else None
exec(R('acts_l4.py'))
for _f in 'abcde':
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
