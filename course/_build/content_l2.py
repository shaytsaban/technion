# Meeting 2. The content is in four files; this one holds the meta data, the shared data and the SQL of the bistro.
LMETA = dict(date='30.11.2026', draft=False, title='מישויות לטבלאות',
             h1=('מישויות', 'לטבלאות'),
             sub='הפתק של ביסטרו אולאף הופך היום למודל נתונים שעונה למנהל: טבלאות, עמודות וכללים, מזהים ומפתחות, וקשרים בין טבלאות.',
             cover='מאיפה באות טבלאות, הגיליון שנשבר ושלוש התקלות, נרמול, סוגי נתונים ואילוצים, מזהה ראשי ומפתח זר, וסוגי הקשרים בין טבלאות.',
             next_h='מהתרשים למסד עובד',
             next_t='במפגש 3 חוזרים לאט, צעד אחר צעד, על סוגי הנתונים, הכללים, המפתחות והקשרים, ומתרגלים אותם בגרירה. אחר כך פותחים מעבדת SQL אמיתית בדפדפן, בונים את טבלת שורות ההזמנה ואת התרשים המלא, ומריצים את הפקודות בעצמנו.')
HAVE_END = ''
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל פקודת SQL עם התוצאה שלה והטבלה כפי שהיא בסוף, תמונות מהמצגת, ומילון המושגים של המפגש.'
SUMMARY_FIGS = {'s-big': 'מפת המפגש: מהפתק, דרך הטבלאות והמפתחות, אל ה-SQL ולוח המנהל, ובחזרה לפתק.', 'a-case': 'מפת הפעילות של העמותה, תחנה אחר תחנה.',
                'e-inst': 'שלושה סוגי קשר, על שורות אמיתיות.'}


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


# the road map as shown in class (8 parts); parts 6 to 8 moved to meeting 3
THREAD_FULL = ['מהתהליך לנתונים', 'הגיליון של אתי', 'עמודות וכללים', 'מזהים ומפתחות', 'קשרים', 'שורות ההזמנה', 'התרשים המלא', 'SQL והתוצר']
THREAD_L = ['מהתהליך לנתונים', 'הגיליון של אתי', 'עמודות וכללים', 'מזהים ומפתחות', 'קשרים']
SART.update({'a-sortw': '🎙️', 'b-sortan': '💥', 'b-sortf': '🧭', 'c-sortt': '🔤', 'e-sortr': '🔗', 'f-sorta': '🧾', 'h-events': '⚡'})

# The practice case. Every slide on it carries the badge, so that the class always knows which case is on the screen.
AMUTA = set()


def AM(*ids):
    AMUTA.update(ids)


exec(R('content_bistro.py'))

exec(R('content_g2.py'))
GL_LESSON = [k for k in GL_LESSON if k not in ('junc', 'erd', 'assume', 'dict', 'ddl', 'dml', 'join')]   # those come in meeting 3
for _f in 'abc':
    exec(R(f'content_l2{_f}.py'))

# the badge of the practice case
for _s in SL:
    if _s['id'] in AMUTA:
        _s['cls'] = (_s['cls'] + ' amuta').strip()
        _s['kick'] = '🛋️ מגרש האימון: עמותת ״יד שנייה״ · ' + (_s['kick'] or '')

