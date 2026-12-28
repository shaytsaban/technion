# Meeting 8, part 2: set the database up in the cloud: a project, the two new tables, the rules, a file that is loaded with care, and an index.
_T = lambda rows, act=None: '<div class="sbt">' + ''.join(f'<p class="{"on" if i == act else ""}">{r}</p>' for i, r in enumerate(rows)) + '</div>'
opener(2, 'מסד בענן', 'פותחים מסד אמיתי, בונים בו את טבלת ההזמנות, ומכניסים אליו את מה שכתוב היום במחברת.',
       ['פתיחת פרויקט, מסך אחר מסך', 'משיחת טלפון לטבלה', 'הכללים, וארבעה ניסיונות לשבור אותם', 'טעינה מקובץ, בלי ללכלך', 'אינדקס: למצוא מהר'], 55,
       note='**במחשב שלכם:** אפשר לפתוח חשבון ולעבוד יחד, או לעקוב על המסך ולעשות את זה בבית. המסכים כאן הם הדמיה, וייתכן שהכפתורים אצלכם ייראו קצת אחרת.')

SS('b-tool', 'מה מקבלים כשפותחים פרויקט',
   T3([('🛢️', 'מסד נתונים אמיתי', 'מסוג Postgres. טבלאות, מפתחות, כללים ו-SQL.', 't1'), ('🖥️', 'מסך ניהול', 'רואים טבלאות, מוסיפים שורות ומריצים שאילתות בדפדפן.', 't2'), ('🔌', 'כתובת לאתר', 'האתר והשרת פונים אליה כדי לקרוא ולכתוב.', 't3')]) +
   BAND('tip', 'יש עוד ספקים שנותנים את זה. **בוחרים אחד, ולומדים את העיקרון:** מה שנעשה היום נראה דומה אצל כולם.', 4) + SRC([('Supabase, מסמכי ההדרכה: מסד הנתונים', 'https://supabase.com/docs/guides/database/tables')]), kick='הכלי')

SS('b-s1', 'מסך 1: פרויקט חדש',
   ROW(WIN('פרויקט חדש', '<div class="fm"><label>Project name</label><u>bistro-test</u><label>Database password</label><u>••••••••••••</u><label>Region</label><u>Europe</u><span class="fbtn">Create new project</span></div>', url='supabase.com'),
       '<div>' + CARD('<b class="ct">✍️ מה ממלאים, ולמה</b>' + UL(['**שם:** `bistro-test`. המילה test בשם מונעת טעות של יום אחד', '**סיסמת המסד:** ארוכה, ונשמרת במנהל סיסמאות. לא במחברת ולא בקבוצת הווטסאפ', '**אזור:** קרוב לסועדים, כדי שהתשובה תגיע מהר'], 1, 'blt')) + '</div>', cls='wsplit') +
   BAND('dg', '**קודם פרויקט לניסוי.** את הפרויקט האמיתי, `bistro-live`, פותחים רק כשהכול עובד.', 4), kick='עושים יחד')

SS('b-s2', 'מסך 2: יש שתי דרכים ליצור טבלה',
   ROW(WIN('Table Editor', '<div class="fm"><label>Name</label><u>guests</u><label>Columns</label><u>phone · varchar · 🔑</u><u>guest_name · varchar</u><span class="fbtn">Save</span></div>', url='supabase.com'),
       WIN('SQL Editor', CODE(GUESTS_T) + '<span class="fbtn">Run</span>', url='supabase.com'), cls='wsplit') +
   ST(1, TX('**אותה תוצאה.** במסך ממלאים שדות. ב-SQL מריצים טקסט שאפשר לשמור, לבדוק, ולהריץ שוב במסד השני.'), cls='band tip') +
   ST(2, TX('לכן בפרויקט עובדים עם הטקסט: **כשעוברים מניסוי לאמיתי, מריצים את אותו קובץ,** ולא נזכרים מה לחצנו.'), cls='band dg'), kick='עושים יחד')

KIN('b-call', 'משיחת טלפון לשורה', 'משיחת טלפון לשורה בטבלה', 'שיחה רגילה בביסטרו. כל פרט שלידיה רושמת במחברת הוא עמודה.',
    ['״שלום, אפשר שולחן ל**יום חמישי?**״', '״בשעה **שבע.** נהיה **ארבעה.**״', '״על שם **עידו,** הטלפון 052-0000102.״', 'לידיה מסתכלת במפה, ובוחרת **שולחן 4.**', 'חמישה פרטים מהשיחה, ואחד שהביסטרו קבע. **זו שורה.**'],
    [('יום חמישי, 21.1', [None, (520, 40, 'kp1'), (520, 40, 'kp1'), (520, 40, 'kp1'), (520, 40, 'kp1'), (608, 300, 'kp1')], 'kt'),
     ('19:00', [None, None, (330, 100, 'kp2'), (330, 100, 'kp2'), (330, 100, 'kp2'), (494, 300, 'kp2')], 'kt nw'), ('4 אנשים', [None, None, (520, 100, 'kp3'), (520, 100, 'kp3'), (520, 100, 'kp3'), (380, 300, 'kp3')], 'kt nw'),
     ('עידו', [None, None, None, (330, 160, 'kp4'), (330, 160, 'kp4'), (266, 300, 'kp4')], 'kt nw'), ('<bdi>052-0000102</bdi>', [None, None, None, (520, 160, 'kp4'), (520, 160, 'kp4'), (114, 300, 'kp4')], 'kt'),
     ('שולחן 4', [None, None, None, None, (520, 220, 'kp5'), (0, 300, 'kp5')], 'kt nw')],
    'טבלה טובה מתחילה מהשיחה, לא מהמחשב.', hh=390,
    marks=[(10, 40, 280, 60, '<span class="ksay">☎️ השיחה</span>', 1, '', 5), (0, 250, 760, 40, '<div class="khd"><i style="left:608px;width:150px">מתי</i><i style="left:494px;width:112px">שעה</i><i style="left:380px;width:112px">כמה</i><i style="left:266px;width:112px">שם</i><i style="left:114px;width:150px">טלפון</i><i style="left:0px;width:112px">שולחן</i></div>', 5, '')],
    pdf=TABLE(['מתי', 'שעה', 'כמה', 'שם', 'טלפון', 'שולחן'], [['21.1.2027', '19:00', '4', 'עידו', '052-0000102', '4']]), kick='מהחיים לטבלה')

SS('b-two', 'למה שתי טבלאות, ולא אחת',
   P('תמר הזמינה פעמיים. בכל שיחה לידיה כתבה את השם אחרת.') +
   ROW('<small class="ttl">טבלה אחת</small>' + MINI(['שולחן', 'מתי', 'שם', 'טלפון'], [['2', '21.1', 'תמר', '050-0000101'], ['4', '28.1', 'תמר ל.', '050-0000101'], ['6', '4.2', 'תמי', '050-0000101']], marks={(0, 2): 'r', (1, 2): 'r', (2, 2): 'r'}, cls='lg'),
       ST(1, '<small class="ttl">guests</small>' + MINI(['phone 🔑', 'guest_name'], [['050-0000101', 'תמר']], marks={(0, 1): 'g'}, cls='lg') + '<small class="ttl">reservations</small>' + MINI(['table_no', 'res_date', 'phone 🔗'], [['2', '21.1', '050-0000101'], ['4', '28.1', '050-0000101'], ['6', '4.2', '050-0000101']], cls='lg'))) +
   BAND('dg', 'השם נשמר **פעם אחת,** וההזמנות מצביעות אליו דרך הטלפון. כדי לתקן שם משנים שורה אחת.', 2), kick='נרמול, על מקרה חדש')

SS('b-erd', 'איפה הטבלאות החדשות מתחברות',
   ERD([('g', 20, 60, 270, 'guests', 'סועדים', [('phone', 'pk'), ('guest_name', '')], 1),
        ('r', 435, 10, 300, 'reservations', 'הזמנות מקום', [('reservation_id', 'pk'), ('table_no', 'fk'), ('phone', 'fk'), ('res_date', ''), ('slot', ''), ('party_size', ''), ('status', ''), ('request_id', '')], 2),
        ('t', 880, 60, 270, 'dining_tables', 'שולחנות, כבר קיימת', [('table_no', 'pk'), ('seats', '')], 3)],
       [('g', 'r', '1N', 'סועד מזמין', 2), ('t', 'r', '1N', 'שולחן מוזמן', 3)], h=330) +
   BAND('tip', '**orders היא מה שאכלו. reservations היא מה שהובטח.** הזמנת מקום יכולה להתבטל, ויכולה להסתיים בלי שהזמינו אף מנה.', 4), kick='התרשים')

DRAG('b-rules', 'הכללים של הטבלה', 'פעילות: משלימים את הכללים', 'גררו לכל משבצת את הכלל המתאים. בסוף המסד מריץ את הפקודה באמת.',
     ['CREATE TABLE reservations (', '  reservation_id INTEGER ⟦a⟧,', '  table_no INTEGER NOT NULL,', '  phone VARCHAR(15) NOT NULL,', '  res_date DATE ⟦b⟧,', "  slot VARCHAR(5) NOT NULL ⟦c⟧ (slot IN ('19:00', '21:00')),", '  party_size INTEGER NOT NULL CHECK (party_size ⟦d⟧ 1 AND 8),', '  FOREIGN KEY (table_no) ⟦e⟧ dining_tables(table_no)', ');'],
     [('PRIMARY KEY', 'איך מבדילים בין שתי הזמנות?', 'המזהה הראשי.', 'לכל הזמנה מספר משלה.'), ('NOT NULL', 'אפשר להזמין שולחן בלי תאריך?', 'שדה חובה.', 'בלי תאריך אין הזמנה.'),
      ('CHECK', 'יש רק שתי שעות ישיבה. איך אוכפים?', 'בדיקה של הערך.', 'שעה אחרת נדחית.'), ('BETWEEN', 'טווח, משני הצדדים.', 'בין 1 ל-8.', 'השולחן הגדול ביותר: 8 מקומות.'),
      ('REFERENCES', 'השולחן חייב להיות קיים.', 'מצביע לטבלה אחרת.', 'אי אפשר להזמין את שולחן 5: אין כזה.')],
     extra=['UNIQUE', 'LIKE'], res_left=False, setup=SETUP('dining_tables'), result=_OK('הטבלה נוצרה. בטבלה המלאה יש גם מפתח זר לטלפון, מצב ההזמנה ומספר בקשה.'), kick='גוררים', story='לביסטרו שתי ישיבות בערב: `19:00` ו-`21:00`. ארבעה שולחנות: 2, 4, 6 ו-9.')

_b = DB7(BASE7)
_TRY = [("INSERT INTO reservations (table_no, phone, res_date, slot, party_size)\nVALUES (4, '050-0000101', '2027-01-28', '19:00', 0);", 'CHECK'), ("INSERT INTO reservations (table_no, phone, res_date, slot, party_size)\nVALUES (5, '050-0000101', '2027-01-28', '19:00', 3);", 'FOREIGN'),
        ("INSERT INTO reservations (table_no, phone, res_date, slot, party_size)\nVALUES (4, '050-0000101', '2027-01-28', '20:30', 3);", 'CHECK'), ("INSERT INTO reservations (table_no, phone, res_date, slot, party_size)\nVALUES (4, '050-0000101', '2027-01-28', '19:00', 3);", None)]
_er = [ERRQ(_b, s) if k else '' for s, k in _TRY]
for (_s, _k), _e in zip(_TRY, _er): assert not _k or _k in _e, (_k, _e)
_L7 = lambda n, t: [(n, x) for x in t.split('\n')]
DBTOOL('b-try', 'ארבעה ניסיונות לשבור', 'ארבעה ניסיונות. כמה מהם יעברו?', 'לפני כל הרצה, הכיתה מצביעה: עובר, או נדחה?',
       ['0 אנשים. **✘** הכלל `BETWEEN 1 AND 8`.', 'שולחן 5. **✘** אין שולחן כזה.', 'השעה `20:30`. **✘** יש רק שתי ישיבות.', 'שולחן 4, `19:00`, שלושה. **✔**'],
       [dict(lines=_L7(i + 1, s), run=i + 1, expect=('err:' + e) if e else 'n:1', he=['הכמות אינה בטווח.', 'השולחן לא קיים.', 'השעה אינה ברשימה.', 'נשמרה שורה אחת.'][i]) for i, ((s, k), e) in enumerate(zip(_TRY, _er))],
       'שלוש טעויות נעצרו, **בלי שורת קוד אחת באתר.** הכללים שומרים גם כשמישהו כותב לטבלה בדרך אחרת.', setup=BASE7, grid='minmax(0,0.75fr) minmax(0,1.5fr)', kick='במסד אמיתי')

_RAW = [('1', '4', '052-0000102', '2027-02-04', '19:00', '4'), ('2', '2', '050-0000101', '2027-02-04', '19:00', '2'), ('3', 'ליד החלון', '054-0000103', '2027-02-04', '19:00', '5'), ('4', '6', '054-0000103', '2027-02-04', '21:00', '6'),
        ('5', '9', '052-0000102', '2027-02-05', '19:00', '12'), ('6', '4', '', '2027-02-05', '21:00', '3'), ('7', '9', '050-0000101', '2027-02-05', '21:00', '7'), ('8', '2', '054-0000103', '2027-02-06', '19:00', '2')]
_RAWT = """CREATE TABLE raw_bookings (
  line INTEGER, table_no TEXT, phone TEXT,
  res_date TEXT, slot TEXT, party_size TEXT
);"""
_RAWD = 'INSERT INTO raw_bookings VALUES ' + ', '.join('(' + r[0] + ', ' + ', '.join(f"'{x}'" for x in r[1:]) + ')' for r in _RAW) + ';'
_MOVE = """INSERT INTO reservations (table_no, phone, res_date, slot, party_size)
SELECT table_no, phone, res_date, slot, party_size
FROM raw_bookings
WHERE table_no IN (SELECT table_no FROM dining_tables)
  AND phone <> ''
  AND party_size BETWEEN 1 AND 8;"""
_REST = """SELECT line, table_no, phone, party_size FROM raw_bookings
WHERE table_no NOT IN (SELECT table_no FROM dining_tables)
  OR phone = '' OR party_size NOT BETWEEN 1 AND 8;"""
_RAWT2 = _RAWT.replace('table_no TEXT', 'table_no TEXT').replace('party_size TEXT', 'party_size INTEGER')
_b2 = DB7(BASE7, _RAWT2, _RAWD); _n0 = _b2.execute('SELECT COUNT(*) FROM reservations').fetchone()[0]
_b2.execute(_MOVE); _nin = _b2.execute('SELECT COUNT(*) FROM reservations').fetchone()[0] - _n0; _rej = _b2.execute(_REST).fetchall()
assert (_nin, len(_rej)) == (5, 3), (_nin, _rej)
_pin = _b2.execute("SELECT SUM(party_size) FROM reservations WHERE res_date >= '2027-02-04'").fetchone()[0]; _prej = sum(r[3] for r in _rej); _pall = sum(int(r[5]) for r in _RAW); assert _pin + _prej == _pall

SS('b-csv', 'המחברת הופכת לקובץ',
   P('לידיה הקלידה את ההזמנות של תחילת פברואר מהמחברת לגיליון, ושמרה כ[[csv|קובץ CSV]]: **טבלה שנשמרת כטקסט.**') +
   (CARD('<b class="ct">📄 כך זה נראה בקובץ</b>' + CODE('line,table_no,phone,res_date,slot,party_size\n' + '\n'.join(','.join(r) for r in _RAW[:2]), 'sm')) + ST(1, '<b class="ct">▦ וכך כטבלה</b>' + MINI(['line', 'table_no', 'phone', 'res_date', 'slot', 'party_size'], [list(r) for r in _RAW[:2]], cls='lg'), cls='card')) +
   BAND('dg', 'לקובץ **אין כללים.** מישהו יכול לכתוב ״ליד החלון״ במקום מספר שולחן, ושום דבר לא יעצור אותו. עד המסד.', 2), kick='להביא נתונים קיימים', cls='csv7')

GRIDPICK('b-dirty', 'שלוש שורות שלא ייכנסו', 'פעילות: איפה הבעיה?', 'בקובץ שמונה שורות. בשלוש מהן יש תא שהמסד לא יקבל. לחצו על שלושת התאים.',
         [f'שורה {r[0]} · {int(r[3][-2:])}.2, {r[4]}' for r in _RAW], ['שולחן', 'טלפון', 'אנשים'], {(2, 0), (4, 2), (5, 1)}, cells=[[r[1], r[2] or '(ריק)', r[5]] for r in _RAW], hint='לחצו על תא שהמסד ידחה.',
         why={(2, 0): '״ליד החלון״ אינו מספר שולחן. לידיה יודעת איזה שולחן זה. המסד לא.', (4, 2): '12 אנשים, והשולחן הגדול ביותר הוא ל-8.', (5, 1): 'בלי טלפון אי אפשר להודיע על שינוי.'}, wrong='התא הזה תקין.')

SS('b-stage', 'קודם לחדר המתנה',
   FLOW([('📄', 'הקובץ', '8 שורות'), ('🚪', 'טבלת קליטה', 'בלי כללים'), ('🔎', 'בדיקה', 'שאילתה אחת'), ('✅', 'reservations', '5 שורות'), ('✍️', 'חזרה ללידיה', '3 שורות')]) +
   ROW(CARD('<b class="ct">✘ ישר לטבלה האמיתית</b>' + P('הטעינה נעצרת בשורה 3. **מה נכנס ומה לא?** צריך לחפש.', 'sm'), 6, cls='badc'), CARD('<b class="ct">✔ דרך טבלת קליטה</b>' + P('הקובץ נכנס כמו שהוא. רק שורות תקינות ממשיכות, **והשאר לא הולכות לאיבוד.**', 'sm'), 7)) +
   BAND('tip', '[[staging|טבלת קליטה]] (Staging table): חדר המתנה לנתונים שהגיעו מבחוץ. במסך: Table Editor, ואז Import data from CSV.', 8), kick='לטעון בלי ללכלך')

DBTOOL('b-load', 'מעבירים רק מה שתקין', 'מעבירים רק את השורות התקינות', 'הקובץ כבר נמצא בטבלת הקליטה, `raw_bookings`. עכשיו שתי שאילתות. ב-Supabase הנוסח מעט שונה, והוא נמצא בקובץ של שיעורי הבית.',
       ['`INSERT ... SELECT`: מעתיקים שורות **מטבלה לטבלה.**', 'שלושה תנאים, אחד לכל סוג טעות. **5 שורות עברו.**', 'ואותם תנאים, הפוך: **מי נשארה בחוץ?**', 'הרשימה הזאת הולכת ללידיה.'],
       [dict(lines=_L7(1, '\n'.join(_MOVE.split('\n')[:3])) + _L7(2, '\n'.join(_MOVE.split('\n')[3:])), run=2, expect='n:5', he='5 שורות נוספו.'), dict(lines=_L7(3, _REST), run=4, he='3 שורות: 3, 5 ו-6.', rows=[[str(x) for x in r] for r in _rej])],
       'שורה שנדחתה אינה נעלמת. **היא הופכת למשימה של מישהו.**', tables=RG(['line', 'table_no', 'phone', 'party_size'], _rej, 3), setup=BASE7 + '\n' + _RAWT2 + '\n' + _RAWD, grid='minmax(0,0.8fr) minmax(0,1.4fr)', kick='במסד אמיתי')

PREDICT('b-done', 'הטעינה עברה בלי שגיאה. גמרנו?', 'המסך כותב: 5 שורות נוספו. מה עושים עכשיו?', ['ממשיכים הלאה', 'סופרים, ומשווים לקובץ', 'טוענים שוב, ליתר ביטחון'], 1,
        '״בלי שגיאה״ אומר שהמסד קיבל את מה שנשלח. **הוא לא יודע מה היה אמור להישלח.** וטעינה נוספת תכפיל את ההזמנות.')

SS('b-control', 'שני מספרים שחייבים להיסגר',
   TV(['', 'בקובץ', 'נכנסו', 'חזרו ללידיה', 'נסגר?'], [['שורות', str(len(_RAW)), str(_nin), str(len(_rej)), f'g|✔ {_nin} ועוד {len(_rej)}'], ['אנשים', str(_pall), str(_pin), str(_prej), f'g|✔ {_pin} ועוד {_prej}']]) +
   ST(3, TX('[[control|סכום בקרה]]: סופרים לפני, סופרים אחרי. **שני המספרים יחד תופסים גם שורה שחסרה, וגם שורה שהשתבשה.**'), cls='band dg') +
   ST(4, TX('זה גם מה שנועה שולחת לאולאף: ״בקובץ היו 8 הזמנות. 5 במערכת, 3 אצל לידיה לבירור.״'), cls='band tip'), kick='להוכיח')

_ex = lambda c, q: c.execute('EXPLAIN QUERY PLAN ' + q).fetchall()[0][3]
_FQ = "SELECT * FROM reservations WHERE phone = '054-0000103';"
_c3 = DB7(BASE7); _p1 = _ex(_c3, _FQ); _c3.execute('CREATE INDEX by_phone ON reservations (phone)'); _p2 = _ex(_c3, _FQ)
assert _p1.startswith('SCAN') and 'by_phone' in _p2, (_p1, _p2)
_names = ['תמר', 'עידו', 'רות', 'נעמה', 'גיל', 'שיר', 'אבי', 'מיה']
_sorted = sorted(range(8), key=lambda i: _names[i])
_px = lambda i: 20 + (7 - i) * 92
KIN('b-index', 'למצוא את מיה', 'למצוא את מיה בין אלפי סועדים', 'סועדת מתקשרת: ״יש לי הזמנה, על שם מיה״. איך המסד מוצא אותה?',
    ['ההזמנות שמורות לפי הסדר שבו נכנסו. מיה אי שם.', 'בלי עזרה, המסד קורא שורה, ועוד שורה, **עד הסוף.** שמונה קריאות.', 'בצד אפשר להחזיק **רשימה ממוינת לפי שם,** כמו מפתח בסוף ספר.', 'ברשימה ממוינת לא קוראים הכול. פותחים באמצע, ומתקרבים. **שלוש קריאות.**'],
    [(_names[i], [(_px(i), 70), (_px(i), 70), (_px(i), 70, 'kok' if i == 7 else 'kp2'), (_px(i), 70), (_px(i), 70)], 'kt ks') for i in range(8)] +
    [(_names[j], [None, None, None, (_px(p), 250, 'kp1'), (_px(p), 250, 'kok' if _names[j] == 'מיה' else ('kp2' if p in (3, 1) else 'kp1'))], 'kt ks') for p, j in enumerate(_sorted)],
    'לרשימה כזאת קוראים [[index|אינדקס]] (Index). בשמונה שורות ההבדל קטן. במיליון שורות: כמיליון קריאות, מול כעשרים.', hh=350, w=760,
    marks=[(0, 20, 760, 36, 'הטבלה, לפי סדר ההגעה', 1, 'kcap'), (180, 140, 400, 40, '<span class="ksay red">8 קריאות</span>', 2, '', 3), (0, 200, 760, 36, 'האינדקס, לפי הא״ב', 3, 'kcap'), (180, 306, 400, 40, '<span class="ksay green">3 קריאות</span>', 4, '')],
    pdf=TABLE(['', 'כמה שורות קוראים, מתוך 8'], [['בלי אינדקס', '8'], ['עם אינדקס', '3']]), kick='תמונה, ואז שם')
assert [_names[j] for j in _sorted].index('מיה') == 2, [_names[j] for j in _sorted]

DBTOOL('b-idx', 'שואלים את המסד איך הוא מחפש', 'שואלים את המסד: איך תחפש?', '`EXPLAIN QUERY PLAN` לא מריץ את השאילתה. הוא מראה **איך** המסד מתכוון למצוא את השורות. ב-PostgreSQL כותבים רק `EXPLAIN`.',
       ['בלי אינדקס: `SCAN`, קורא את כל הטבלה.', 'יוצרים אינדקס על עמודת הטלפון.', 'אותה שאלה, תשובה אחרת: `SEARCH`, **הולך ישר לשורה.**'],
       [dict(lines=_L7(1, 'EXPLAIN QUERY PLAN\n' + _FQ), run=1, he='`' + _p1 + '`'), dict(lines=_L7(2, 'CREATE INDEX by_phone\n  ON reservations (phone);'), run=2, he='האינדקס נוצר.'), dict(lines=_L7(3, 'EXPLAIN QUERY PLAN\n' + _FQ), run=3, he='`' + _p2 + '`')],
       'השאילתה לא השתנתה, והתוצאה לא השתנתה. **רק הדרך התקצרה.**', setup=BASE7, grid='minmax(0,0.8fr) minmax(0,1.4fr)', kick='במסד אמיתי')

PREDICT('b-cost', 'אז נוסיף אינדקס לכל עמודה?', 'לטבלת ההזמנות שמונה עמודות. למה לא ליצור שמונה אינדקסים?', ['כי זה אסור', 'כי כל כתיבה תצטרך לעדכן גם אותם', 'כי הקריאה תאט'], 1,
        'כל הזמנה חדשה נכתבת לטבלה, **ואחר כך לכל אינדקס.** יוצרים אינדקס רק לעמודה שמחפשים לפיה הרבה. בביסטרו: הטלפון, והתאריך.')

SS('br-b', 'הפסקה', '<div class="brk"><span>☕</span><p>' + TX('שאלה להפסקה: באיזה קובץ בעבודה שלכם יש ״ליד החלון״, **ערך שכל העובדים מבינים, ומחשב לא?**') + '</p></div>')
