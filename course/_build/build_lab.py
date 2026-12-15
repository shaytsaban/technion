# The course SQL lab: a real SQLite database in the browser (sql.js), with guided missions.
# Run: python3 build_lab.py  ->  ../lab/index.html (+ sql-wasm.js, sql-wasm.wasm copied once into ../lab/)
# Every mission is checked here, in SQLite, before the page is written: the solution must pass its own check.
import os, re, json, sys, sqlite3, html as _html
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
R = lambda f: open(os.path.join(H, f), encoding='utf8').read()
MODE = 'deck'
LESSON = 3
exec(R('content_a.py'))
exec(R('content_bistro.py'))
OUT = os.path.join(H, '..', 'lab')
os.makedirs(OUT, exist_ok=True)

BISTRO = ('-- ביסטרו אולאף: מסד הנתונים של הקורס\n-- ' + COURSE + ', ' + INST + '\n\nPRAGMA foreign_keys = ON;\n\n'
          + '\n\n'.join(SQL_T[n] for n in SQL_ORDER) + '\n\n' + '\n'.join(SQL_D[n] for n in SQL_ORDER) + '\n')
AMUTA_STARTER = open(os.path.join(OUT, 'amuta_starter.sql'), encoding='utf8').read() if os.path.exists(os.path.join(OUT, 'amuta_starter.sql')) else ''

LOAD = 'LOAD:bistro'


def M(mid, title, story, task, explain, solution, check, hints, success, blank=None, chips=(), pre='', copy=None, miss=None, solve=None, nobuild=False):
    """One mission. check: dict(type='select'|'state'|'error'|'tables'|'anyselect', ...). solve: [(part of the solution, what it does)]."""
    return dict(id=mid, title=title, story=TX(story), task=TX(task), explain=[TX(x) for x in explain], solution=solution, check=check, hints=[TX(x) for x in hints],
                success=TX(success), blank=blank, chips=list(chips), pre=pre, copy=copy, miss=TX(miss) if miss else '', solve=[(a, TX(b)) for a, b in (solve or [])], nobuild=nobuild)


TRACKS = [
    dict(id='A', name='הכירו את הכלי', start='empty', note='טוענים מסד, מריצים, מדביקים, ושומרים קובץ.', missions=[
        M('A1', 'טוענים את מסד הביסטרו',
          'עד עכשיו המסד של הביסטרו חי בשקפים. כאן הוא מסד אמיתי: אפשר לשאול אותו, לשנות אותו, ואפילו לשבור אותו, בלי שום סיכון.',
          'לחצו על **📥 טעינת מסד הביסטרו** בסרגל העליון.',
          ['המעבדה היא מסד SQLite אמיתי, שרץ בתוך הדפדפן שלכם. שום דבר לא נשלח לשרת, ושום דבר לא נשמר אצל אחרים.',
           'הכפתור מריץ **סקריפט**: רשימה של פקודות SQL, אחת אחרי השנייה. שש פקודות `CREATE TABLE` בונות את הטבלאות, ופקודות `INSERT` ממלאות אותן.',
           'אחרי הטעינה, ב**עץ הטבלאות** יופיעו שש הטבלאות של הביסטרו, ולידן מספר השורות. לחיצה על טבלה פותחת את העמודות שלה: 🔑 מזהה ראשי, 🔗 מפתח זר.'],
          LOAD, dict(type='tables', n=6), ['הכפתור נמצא בסרגל העליון, הראשון מימין.', 'אם המסד כבר טעון, אפשר ללחוץ שוב: הוא נבנה מחדש מאפס.'],
          'המסד של הביסטרו טעון: שש טבלאות, ובהן המלצרים, המנות וארבע ההזמנות של חמישי בערב. **זה אותו מסד בדיוק שבנינו במפגש 2.**',
          solve=[('📥 טעינת מסד הביסטרו', 'מריץ את הסקריפט של הביסטרו על מסד ריק.')]),
        M('A2', 'מה יש בתפריט?',
          'אולאף רוצה לראות את התפריט כפי שהמסד רואה אותו, עם המחירים, בלי לפתוח גיליון.',
          'השלימו בעורך את השאילתה שמחזירה את כל העמודות ואת כל השורות של טבלת המנות, `dishes`, והריצו.',
          ['פקודה שקוראת נתונים מתחילה ב-`SELECT`: ״בחרו״. היא אינה משנה אף שורה.', 'הכוכבית `*` פירושה: כל העמודות.',
           '`FROM dishes`: מאיזו טבלה. ונקודה-פסיק בסוף: כאן הפקודה נגמרת.', 'מריצים בכפתור **▶ הרצה**, או ב-Ctrl+Enter.'],
          'SELECT * FROM dishes;', dict(type='select', rows=[['1', 'פסטה', '62', '1'], ['2', 'סלט', '44', '1'], ['3', 'דג', '96', '1'], ['4', 'מרק', '38', '1'], ['5', 'סטייק', '128', '1'], ['6', 'קינוח', '34', '1']]),
          ['שאילתה שקוראת נתונים מתחילה במילה שפירושה ״בחרו״.', 'המילה השנייה אומרת מאיזו טבלה: ״מתוך״.', 'הפקודה המלאה: `SELECT * FROM dishes;`'],
          'זה התפריט: שש מנות, מחיר וזמינות. **ה-1 בעמודה available הוא ״כן״:** כך SQLite שומר את TRUE.',
          blank='SELECT ___ ___ dishes;', chips=['*', 'FROM', 'WHERE', 'INTO'],
          solve=[('SELECT', 'בחרו, כלומר קראו נתונים.'), ('*', 'את כל העמודות.'), ('FROM dishes', 'מתוך טבלת המנות.'), (';', 'כאן הפקודה נגמרת.')]),
        M('A3', 'מעתיקים פקודה ומדביקים',
          'לרוב לא מקלידים פקודה מאפס. מקבלים אותה ממסמך, מהסיכום של המפגש, מעמית, או מעוזר AI, ומדביקים בעורך.',
          'לחצו על **📋 העתקת הפקודה** כאן למטה. לחצו בעורך, הדביקו (Ctrl+V, ובמק ⌘+V), קראו את הפקודה, והריצו.',
          ['לפני שמריצים פקודה שהודבקה, קוראים אותה: על איזו טבלה היא פועלת, והאם היא רק קוראת, או גם משנה.',
           'הפקודה הזאת רק קוראת: שם וטלפון של כל המלצרים הפעילים. `WHERE` מסנן את השורות.', 'אם ההדבקה לא עובדת, אפשר גם ללחוץ על **📋 הדבקה** בסרגל העליון.'],
          'SELECT name, phone FROM waiters WHERE active = TRUE;', dict(type='select', rows=[['יוסי', '050-0000017'], ['יוסי', '054-0000023'], ['דנה', '053-0000026'], ['עומר', '052-0000031']]),
          ['הכפתור ״העתקת הפקודה״ נמצא בכרטיס הזה, מתחת להסבר.', 'לחצו בתוך העורך לפני ההדבקה, כדי שהסמן יהיה שם.', 'הפקודה: `SELECT name, phone FROM waiters WHERE active = TRUE;`'],
          'ארבעה מלצרים פעילים, עם טלפון. **הרגל הנכון:** קוראים כל פקודה שמודבקת, לפני ההרצה.',
          copy='SELECT name, phone FROM waiters WHERE active = TRUE;',
          solve=[('SELECT name, phone', 'רק שתי עמודות: שם וטלפון.'), ('FROM waiters', 'מתוך טבלת המלצרים.'), ('WHERE active = TRUE', 'רק השורות של מלצרים פעילים.')]),
        M('A4', 'שומרים את המסד כקובץ, ופותחים אותו שוב',
          'ד״ר קונדילה מבקשת את המסד של הביסטרו, כדי להקים אותו על השרת של המסעדה. שולחים לה קובץ אחד, שכל כלי SQL יודע להריץ.',
          'ארבעה צעדים: **💾 ייצוא המסד לקובץ**, אחר כך **🗑️ מסד ריק**, אחר כך **📂 פתיחת קובץ** ובחירת הקובץ ששמרתם, ולבסוף **▶ הרצה**.',
          ['**קובץ SQL** הוא קובץ טקסט רגיל, עם הסיומת `.sql`, ובו פקודות SQL. אפשר לפתוח אותו גם בפנקס רשימות או ב-TextEdit, ולקרוא.',
           '״ייצוא המסד״ כותב קובץ שבונה את המסד מחדש: פקודת `CREATE TABLE` לכל טבלה, ופקודת `INSERT` לכל שורה. הקובץ נשמר בתיקיית ההורדות.',
           '״פתיחת קובץ״ טוענת את הטקסט אל העורך, ולא מריצה אותו. קודם קוראים, ורק אז מריצים. כך עובדים גם בכלים המקצועיים.',
           'דרך נוספת, בלי קובץ: פותחים את הקובץ בעורך טקסט, מעתיקים הכול, ומדביקים כאן בעורך.'],
          LOAD, dict(type='tables', n=6, file=True),
          ['הכפתורים בסרגל העליון, לפי הסדר: ייצוא, מסד ריק, פתיחת קובץ.', 'הקובץ נשמר בשם `bistro.sql`, לרוב בתיקיית ההורדות.', 'אחרי פתיחת הקובץ, הטקסט מופיע בעורך. עכשיו ▶ הרצה.'],
          'המסד נבנה מחדש מתוך קובץ. **זה בדיוק מה שד״ר עופרה אור תעשה בשטח:** תריץ את הקובץ על שרת אמיתי.',
          solve=[('💾 ייצוא המסד לקובץ', 'שומר קובץ .sql.'), ('🗑️ מסד ריק', 'מתחילים מאפס.'), ('📂 פתיחת קובץ', 'הטקסט נכנס לעורך.'), ('▶ הרצה', 'המסד נבנה מחדש.')]),
    ]),
    dict(id='B', name='חזרה: עמודות, כללים ומפתחות', start='bistro', note='הספקים של הביסטרו, מהטבלה ועד המפתח הזר.', missions=[
        M('B1', 'טבלה לספקים',
          'אולאף קונה ירקות, דגים ובשר משלושה ספקים. היום הטלפונים שלהם כתובים על פתק שמודבק למקרר במטבח. נועה רוצה טבלה.',
          'השלימו את הגדרת הטבלה `suppliers`: מזהה ספק, שם (חובה), וטלפון. הריצו.',
          ['`CREATE TABLE suppliers ( )`: בונים טבלה חדשה. בין הסוגריים, שורה לכל עמודה: שם, סוג, וכללים. פסיק בין העמודות.',
           'המזהה הוא מספר שלם, `INTEGER`, והוא ה-`PRIMARY KEY`: ייחודי, תמיד קיים, ואינו משתנה.',
           'השם הוא טקסט של עד 40 תווים, `VARCHAR(40)`, והוא חובה: `NOT NULL`.', 'טלפון הוא טקסט, `VARCHAR(15)`, כי לא מחשבים איתו, ואסור לאבד את האפס שבהתחלה.'],
          "CREATE TABLE suppliers (\n  supplier_id INTEGER PRIMARY KEY,\n  name VARCHAR(40) NOT NULL,\n  phone VARCHAR(15)\n);",
          dict(type='state', sql="SELECT name, upper(type), pk, \"notnull\" FROM pragma_table_info('suppliers') ORDER BY cid",
               rows=[['supplier_id', 'INTEGER', '1', '0'], ['name', 'VARCHAR(40)', '0', '1'], ['phone', 'VARCHAR(15)', '0', '0']]),
          ['במשבצת הראשונה: מזהה שהוא מספר שלם.', 'אחרי INTEGER באה המילה שהופכת עמודה למזהה הראשי. ואחרי VARCHAR(40), הכלל שאומר ״חובה״.',
           'ההגדרה המלאה: `supplier_id INTEGER PRIMARY KEY`, `name VARCHAR(40) NOT NULL`, `phone VARCHAR(15)`.'],
          'הטבלה נוצרה. היא מופיעה בעץ הטבלאות, ובה 0 שורות. **מעכשיו הפתק במטבח יכול לרדת מהמקרר.**',
          blank="CREATE TABLE suppliers (\n  supplier_id ___ ___,\n  name ___ ___,\n  phone ___\n);",
          chips=['INTEGER', 'PRIMARY KEY', 'VARCHAR(40)', 'NOT NULL', 'VARCHAR(15)', 'DECIMAL(8,2)', 'BOOLEAN'],
          miss='הטבלה נוצרה, אבל משהו בהגדרה שונה ממה שהמשימה מבקשת. בדקו בעץ הטבלאות את הסוג של כל עמודה. כדי לנסות שוב: **↺ איפוס המשימה**.',
          solve=[('CREATE TABLE suppliers (', 'טבלה חדשה בשם suppliers.'), ('supplier_id INTEGER PRIMARY KEY,', 'מספר שלם, והמזהה הראשי.'),
                 ('name VARCHAR(40) NOT NULL,', 'טקסט עד 40 תווים, חובה.'), ('phone VARCHAR(15)', 'טקסט עד 15 תווים. לא חובה.'), (');', 'סוגרים את הרשימה ואת הפקודה.')]),
        M('B2', 'הספק הראשון',
          'הספק הראשון ברשימה: ״ירקות הגליל״, שמביא ירקות כל בוקר.',
          'השלימו את הפקודה שמוסיפה את הספק, עם המזהה 1 והטלפון `04-6000001`. הריצו.',
          ['`INSERT INTO suppliers`: לאיזו טבלה מוסיפים שורה.', '`(supplier_id, name, phone)`: לאילו עמודות, ובאיזה סדר.',
           '`VALUES (...)`: הערכים, באותו סדר בדיוק. טקסט בין גרשיים בודדים, מספרים בלי גרשיים.'],
          "INSERT INTO suppliers (supplier_id, name, phone)\nVALUES (1, 'ירקות הגליל', '04-6000001');",
          dict(type='state', sql='SELECT * FROM suppliers', rows=[['1', 'ירקות הגליל', '04-6000001']]),
          ['פקודה שמוסיפה שורה מתחילה ב״הכניסו״, ואחריה ״אל תוך״.', 'לפני הערכים באה מילה אחת: ״ערכים״.', "הפקודה המלאה: `INSERT INTO suppliers (supplier_id, name, phone) VALUES (1, 'ירקות הגליל', '04-6000001');`"],
          'שורה אחת נוספה. **שימו לב לטלפון:** הוא נשמר עם האפס שבהתחלה, כי הוא טקסט.',
          blank="___ ___ suppliers (supplier_id, name, phone)\n___ (1, 'ירקות הגליל', '04-6000001');", chips=['INSERT', 'INTO', 'VALUES', 'UPDATE', 'SET'],
          miss='הפקודה רצה, אבל בטבלה אין בדיוק את השורה שהמשימה מבקשת. אם נוספו שתי שורות, או ערך במקום הלא נכון: **↺ איפוס המשימה**, ונסו שוב.',
          solve=[('INSERT INTO suppliers', 'מוסיפים שורה לטבלת הספקים.'), ('(supplier_id, name, phone)', 'לשלוש העמודות, בסדר הזה.'), ("VALUES (1, 'ירקות הגליל', '04-6000001')", 'הערכים, באותו סדר.')]),
        M('B3', 'השומר בכניסה',
          'נועה מקלידה ספק שני מהר, בין שתי הזמנות, ושוכחת את השם. מה המסד יעשה?',
          'לחצו **📋 העתקת הפקודה**, הדביקו בעורך והריצו. קראו את ההודעה של המסד.',
          ['בהגדרה של B1 קבענו: `name VARCHAR(40) NOT NULL`. בלי שם, אין ספק.', 'המסד בודק כל שורה בכניסה. שורה שמפרה כלל לא נשמרת בכלל, אפילו לא בחלקה.',
           'ההודעה באנגלית אומרת בדיוק מה הופר, ובאיזו עמודה. מתחת לה תמצאו את ההסבר בעברית.'],
          "INSERT INTO suppliers (supplier_id, phone)\nVALUES (2, '04-6000002');", dict(type='error', has='NOT NULL'),
          ['הריצו את הפקודה כמו שהיא. במשימה הזאת השגיאה היא התוצאה הנכונה.', 'השגיאה צריכה להזכיר NOT NULL.', 'הפקודה: העתיקו אותה בכפתור שבכרטיס.'],
          'המסד סירב: **NOT NULL constraint failed: suppliers.name.** הכלל שכתבנו בהגדרה עשה את העבודה, ואף ספק בלי שם לא ייכנס.',
          copy="INSERT INTO suppliers (supplier_id, phone)\nVALUES (2, '04-6000002');",
          solve=[('(supplier_id, phone)', 'רק שתי עמודות. השם חסר.'), ('NOT NULL', 'הכלל מההגדרה דוחה את השורה כולה.')]),
        M('B4', 'מתקנים: הספק השני, עם שם',
          'הספק השני הוא ״דגי חוף״, עם הטלפון `04-6000002`.',
          'כתבו מחדש את הפקודה, הפעם עם עמודת השם ועם הערך שלה. הריצו.',
          ['מוסיפים את `name` לרשימת העמודות, ואת הערך `\'דגי חוף\'` למקום המתאים ברשימת הערכים.', 'הסדר של הערכים הוא הסדר של העמודות.'],
          "INSERT INTO suppliers (supplier_id, name, phone)\nVALUES (2, 'דגי חוף', '04-6000002');",
          dict(type='state', sql='SELECT * FROM suppliers ORDER BY supplier_id', rows=[['1', 'ירקות הגליל', '04-6000001'], ['2', 'דגי חוף', '04-6000002']]),
          ['שלוש עמודות, כמו ב-B2.', 'הערכים: 2, השם בגרשיים, והטלפון בגרשיים.', "הפקודה: `INSERT INTO suppliers (supplier_id, name, phone) VALUES (2, 'דגי חוף', '04-6000002');`"],
          'שני ספקים בטבלה. **השגיאה הקודמת לא השאירה שום שארית:** שורה שנדחתה לא נשמרה כלל.',
          blank="INSERT INTO suppliers (supplier_id, ___, phone)\nVALUES (2, ___, '04-6000002');", chips=['name', "'דגי חוף'", 'phone', "'ירקות הגליל'"],
          solve=[('(supplier_id, name, phone)', 'הפעם גם השם.'), ("VALUES (2, 'דגי חוף', '04-6000002')", 'ערך לכל עמודה, באותו סדר.')]),
        M('B5', 'משלוחים: מפתח זר לספק',
          'נועה רוצה לדעת מי הביא מה ומתי. כל משלוח מגיע מספק אחד, ולכל ספק הרבה משלוחים: קשר של אחד לרבים.',
          'השלימו את הגדרת הטבלה `deliveries`, עם מפתח זר לטבלת הספקים. הריצו.',
          ['שתי השאלות: לספק אחד, כמה משלוחים? הרבה. למשלוח אחד, כמה ספקים? אחד. **המפתח הזר יושב בצד של ״רבים״:** בטבלת המשלוחים.',
           'העמודה `supplier_id` בטבלת המשלוחים מחזיקה את המספר של הספק.',
           '`FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)`: כל ערך בעמודה הזאת חייב להופיע כמזהה ראשי בטבלת הספקים.'],
          "CREATE TABLE deliveries (\n  delivery_id INTEGER PRIMARY KEY,\n  supplier_id INTEGER NOT NULL,\n  delivered_on DATE NOT NULL,\n  FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)\n);",
          dict(type='state', sql="SELECT \"table\", \"from\", \"to\" FROM pragma_foreign_key_list('deliveries')", rows=[['suppliers', 'supplier_id', 'supplier_id']]),
          ['המילה הראשונה בשורה האחרונה מכריזה ״מפתח זר״.', 'אחרי העמודה בסוגריים באה המילה ״מפנה אל״, ואחריה הטבלה והעמודה שאליהן מצביעים.', 'השורה: `FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)`'],
          'הטבלה נוצרה, ובעץ הטבלאות מופיע 🔗 ליד `supplier_id`. **מעכשיו המסד עצמו שומר שכל משלוח שייך לספק אמיתי.**',
          blank="CREATE TABLE deliveries (\n  delivery_id INTEGER PRIMARY KEY,\n  supplier_id INTEGER NOT NULL,\n  delivered_on DATE NOT NULL,\n  ___ (supplier_id) ___ ___(supplier_id)\n);",
          chips=['FOREIGN KEY', 'REFERENCES', 'suppliers', 'deliveries', 'PRIMARY KEY'],
          miss='הטבלה נוצרה, אבל בלי מפתח זר לטבלת הספקים. **↺ איפוס המשימה**, ובדקו את השורה האחרונה.',
          solve=[('delivery_id INTEGER PRIMARY KEY', 'מזהה למשלוח.'), ('supplier_id INTEGER NOT NULL', 'המספר של הספק. חובה.'), ('delivered_on DATE NOT NULL', 'מתי הגיע.'),
                 ('FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)', 'הקשר: כל ספק במשלוח חייב להיות קיים.')]),
        M('B6', 'המשלוח הראשון',
          'ביום שני, 7 בדצמבר, ״ירקות הגליל״ (ספק 1) הביאו ירקות.',
          'השלימו את הפקודה שרושמת את המשלוח: מזהה 1, ספק 1, והתאריך `2026-12-07`. הריצו.',
          ['תאריך נכתב בגרשיים, בסדר שנה, חודש, יום. כך המסד יודע למיין ולהשוות תאריכים.', 'הספק 1 קיים בטבלת הספקים, ולכן המפתח הזר מאשר.'],
          "INSERT INTO deliveries (delivery_id, supplier_id, delivered_on)\nVALUES (1, 1, '2026-12-07');",
          dict(type='state', sql='SELECT * FROM deliveries', rows=[['1', '1', '2026-12-07']]),
          ['שלושה ערכים: מזהה המשלוח, מזהה הספק, והתאריך.', 'התאריך בגרשיים: `\'2026-12-07\'`.', "הפקודה: `INSERT INTO deliveries (delivery_id, supplier_id, delivered_on) VALUES (1, 1, '2026-12-07');`"],
          'המשלוח נרשם, והמסד בדק בשקט שספק 1 קיים.',
          blank="INSERT INTO deliveries (delivery_id, supplier_id, delivered_on)\nVALUES (___, ___, ___);", chips=['1', '1', "'2026-12-07'", '9', "'ירקות הגליל'"],
          solve=[('VALUES (1, 1, \'2026-12-07\')', 'משלוח 1, מספק 1, בתאריך הזה.')]),
        M('B7', 'משלוח מספק שאינו קיים',
          'מישהו מקליד משלוח מספק מספר 9. אין ספק כזה בטבלה.',
          'לחצו **📋 העתקת הפקודה**, הדביקו, הריצו, וקראו את ההודעה.',
          ['המפתח הזר בודק כל שורה חדשה: האם הספק 9 קיים בטבלת הספקים?', 'הוא אינו קיים, ולכן השורה נדחית. בלי הכלל הזה, היה נרשם משלוח ״יתום״, שאף אחד לא יודע ממי הגיע.'],
          "INSERT INTO deliveries (delivery_id, supplier_id, delivered_on)\nVALUES (2, 9, '2026-12-08');", dict(type='error', has='FOREIGN KEY'),
          ['הריצו את הפקודה כמו שהיא. גם כאן, השגיאה היא התוצאה הנכונה.', 'השגיאה צריכה להזכיר FOREIGN KEY.', 'הפקודה בכפתור ההעתקה שבכרטיס.'],
          'המסד סירב: **FOREIGN KEY constraint failed.** זו אותה הגנה שעצרה במפגש 2 את ההזמנה של מאיה, מלצרית שעוד לא נרשמה.',
          copy="INSERT INTO deliveries (delivery_id, supplier_id, delivered_on)\nVALUES (2, 9, '2026-12-08');",
          solve=[('supplier_id = 9', 'אין ספק כזה.'), ('FOREIGN KEY', 'המפתח הזר דוחה את השורה.')]),
    ]),
    dict(id='C', name='שורות ההזמנה', start='bistro', note='הזמנה חדשה, המנות שלה, והחשבון.', missions=[
        M('C1', 'דנה פותחת הזמנה',
          'חמישי, 20:05. דנה (מלצרית 26) פותחת הזמנה בשולחן 9, במשמרת הערב (משמרת 1).',
          'השלימו את הפקודה שפותחת את הזמנה 1205. הריצו.',
          ['ההזמנה מחזיקה שלושה מפתחות זרים: שולחן, מלצר ומשמרת. שלושתם חייבים להיות קיימים.', 'את `status` לא כותבים: ברירת המחדל, `DEFAULT \'ממתינה\'`, ממלאת אותו.'],
          "INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at)\nVALUES (1205, 9, 26, 1, '2026-11-26 20:05');",
          dict(type='state', sql='SELECT order_id, table_no, waiter_id, shift_id, status FROM orders WHERE order_id = 1205', rows=[['1205', '9', '26', '1', 'ממתינה']]),
          ['הסדר: מספר הזמנה, שולחן, מלצרית, משמרת, ושעה.', 'דנה היא 26. שולחן 9. משמרת 1.', "הערכים: `(1205, 9, 26, 1, '2026-11-26 20:05')`"],
          'הזמנה 1205 נפתחה, והמצב שלה ״ממתינה״, בלי שכתבנו אותו. **ברירת מחדל חוסכת הקלדה, וגם טעויות.**',
          blank="INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at)\nVALUES (1205, ___, ___, ___, '2026-11-26 20:05');", chips=['9', '26', '1', '17', '4'],
          miss='ההזמנה נוספה, אבל אחד המספרים במקום הלא נכון. בדקו את הסדר: שולחן, מלצרית, משמרת. **↺ איפוס המשימה**, ונסו שוב.',
          solve=[('1205', 'מספר ההזמנה.'), ('9', 'שולחן 9.'), ('26', 'דנה.'), ('1', 'משמרת הערב.'), ("'2026-11-26 20:05'", 'מתי נפתחה.')]),
        M('C2', 'שתי מנות בהזמנה',
          'שולחן 9 מזמין שני סטייקים, וקינוח אחד בלי סוכר.',
          'השלימו את הפקודה שמוסיפה שתי שורות הזמנה: שורה 7 לסטייק (מנה 5) ושורה 8 לקינוח (מנה 6). הריצו.',
          ['כל מנה בהזמנה היא **שורה** בטבלת `order_items`, כמו שורה בחשבונית.', 'בכל שורה: לאיזו הזמנה, איזו מנה, כמה, הערה, ו**המחיר ששולם ברגע ההזמנה**.',
           'אפשר להוסיף כמה שורות בפקודה אחת: סוגריים לכל שורה, ופסיק ביניהן.'],
          "INSERT INTO order_items (item_id, order_id, dish_id, quantity, note, price_paid)\nVALUES (7, 1205, 5, 2, NULL, 128),\n       (8, 1205, 6, 1, 'בלי סוכר', 34);",
          dict(type='state', sql='SELECT item_id, order_id, dish_id, quantity, note, price_paid FROM order_items WHERE order_id = 1205 ORDER BY item_id',
               rows=[['7', '1205', '5', '2', 'NULL', '128'], ['8', '1205', '6', '1', 'בלי סוכר', '34']]),
          ['שתי שורות, כל אחת בסוגריים משלה.', 'הסטייק: 2 יחידות, בלי הערה, 128. הקינוח: יחידה אחת, ״בלי סוכר״, 34.', 'אין הערה? כותבים `NULL`, בלי גרשיים.'],
          'שתי שורות נוספו להזמנה 1205. **שימו לב:** הזמנה אחת, שתי שורות, ולכל שורה הערה וכמות משלה.',
          blank="INSERT INTO order_items (item_id, order_id, dish_id, quantity, note, price_paid)\nVALUES (7, 1205, 5, ___, NULL, 128),\n       (8, 1205, 6, 1, ___, ___);",
          chips=['2', "'בלי סוכר'", '34', '128', "'בלי בצל'"],
          solve=[('(7, 1205, 5, 2, NULL, 128)', 'שני סטייקים, 128 כל אחד.'), ("(8, 1205, 6, 1, 'בלי סוכר', 34)", 'קינוח אחד, עם הערה.')]),
        M('C3', 'החשבונית של שולחן 9',
          'דנה צריכה להדפיס לשולחן 9 חשבון: שם המנה, הכמות והמחיר. השם יושב בטבלת המנות, והכמות בשורות ההזמנה.',
          'השלימו את השאילתה שמחברת את שורות ההזמנה למנות, לפי מזהה המנה, ומחזירה את החשבון של הזמנה 1205. הריצו.',
          ['המסד קורא את השאילתה לפי הסדר הזה: קודם `FROM`, אחר כך `JOIN ... ON`, אחר כך `WHERE`, ורק בסוף `SELECT`.',
           '`FROM order_items JOIN dishes`: מצמידים לכל שורת הזמנה את המנה שלה.', '`ON order_items.dish_id = dishes.dish_id`: לפי מה מצמידים. זה המפתח הזר, בפעולה.',
           '`WHERE order_items.order_id = 1205`: רק השורות של ההזמנה הזאת. `SELECT`: אילו עמודות יופיעו בחשבון.'],
          "SELECT dishes.name, order_items.quantity, order_items.price_paid\nFROM order_items\nJOIN dishes ON order_items.dish_id = dishes.dish_id\nWHERE order_items.order_id = 1205;",
          dict(type='select', rows=[['סטייק', '2', '128'], ['קינוח', '1', '34']], any=True),
          ['המילה שמחברת שתי טבלאות היא ״הצטרפו״.', 'אחרי ON משווים את המפתח הזר בשורות ההזמנה למזהה הראשי של המנות.', 'השורה: `JOIN dishes ON order_items.dish_id = dishes.dish_id`'],
          'החשבון של שולחן 9: סטייק 2 כפול 128, קינוח 1 כפול 34. **שתי טבלאות, ושום עובדה לא הועתקה.**',
          blank="SELECT dishes.name, order_items.quantity, order_items.price_paid\nFROM order_items\n___ dishes ___ order_items.dish_id = ___\nWHERE order_items.order_id = 1205;",
          chips=['JOIN', 'ON', 'dishes.dish_id', 'dishes.price', 'WHERE'],
          solve=[('FROM order_items', '1. מתחילים משורות ההזמנה.'), ('JOIN dishes ON order_items.dish_id = dishes.dish_id', '2. לכל שורה, המנה שלה.'),
                 ('WHERE order_items.order_id = 1205', '3. רק הזמנה 1205.'), ('SELECT dishes.name, order_items.quantity, order_items.price_paid', '4. שם, כמות ומחיר.')]),
        M('C4', 'כמה לשלם?',
          'השולחן מבקש את הסכום. כמות כפול המחיר ששולם, בכל שורה, וסכום של כל השורות.',
          'השלימו את השאילתה שמחשבת את סכום החשבון של הזמנה 1205. הריצו.',
          ['`quantity * price_paid`: לכל שורה, כמות כפול מחיר.', '`SUM( )`: מחבר את התוצאות של כל השורות לשורה אחת.', 'במפגש 4 נעסוק בסיכומים לעומק. כאן רואים רק את הרעיון.'],
          'SELECT SUM(quantity * price_paid) FROM order_items WHERE order_id = 1205;', dict(type='select', rows=[['290']]),
          ['הפונקציה שמחברת ערכים נקראת ״סכום״.', 'בתוך הסוגריים: כמות כפול מחיר.', 'השאילתה: `SELECT SUM(quantity * price_paid) FROM order_items WHERE order_id = 1205;`'],
          '**290 ש״ח:** 256 על שני הסטייקים, ועוד 34 על הקינוח. החשבון נבנה מהשורות, ולא הוקלד ביד.',
          blank='SELECT ___(quantity * ___) FROM order_items WHERE order_id = 1205;', chips=['SUM', 'price_paid', 'COUNT', 'dish_id'],
          solve=[('quantity * price_paid', 'לכל שורה: כמות כפול מחיר.'), ('SUM(...)', 'מחברים את כל השורות.'), ('WHERE order_id = 1205', 'רק ההזמנה הזאת.')]),
        M('C5', 'מנה שאינה בתפריט',
          'טאבלט עם תפריט ישן שולח לשולחן 9 מנה מספר 99. אין מנה כזאת בטבלת המנות.',
          'לחצו **📋 העתקת הפקודה**, הדביקו, הריצו, וקראו את ההודעה.',
          ['בשורות ההזמנה יש מפתח זר למנות. מנה 99 אינה קיימת.', 'המסד דוחה את השורה, והמטבח לא מקבל הזמנה למנה שאין לו מתכון בשבילה.'],
          "INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid)\nVALUES (9, 1205, 99, 1, 50);", dict(type='error', has='FOREIGN KEY'),
          ['הריצו את הפקודה כמו שהיא.', 'השגיאה צריכה להזכיר FOREIGN KEY.', 'הפקודה בכפתור ההעתקה.'],
          'המסד סירב: **FOREIGN KEY constraint failed.** טעות של טאבלט נעצרה לפני שהגיעה למטבח.',
          copy="INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid)\nVALUES (9, 1205, 99, 1, 50);",
          solve=[('dish_id = 99', 'אין מנה כזאת.'), ('FOREIGN KEY', 'המפתח הזר עוצר.')]),
    ]),
    dict(id='D', name='פקודות שמשנות', start='bistro', note='עדכון, שינוי טבלה, ומחיקה זהירה.', missions=[
        M('D1', 'הפסטה מתייקרת',
          'הספק העלה מחיר, ואולאף מחליט: הפסטה עולה מעכשיו 66 ש״ח במקום 62.',
          'השלימו את הפקודה שמעדכנת את המחיר של הפסטה בלבד (מנה 1). הריצו.',
          ['`UPDATE dishes`: באיזו טבלה משנים.', '`SET price = 66`: מה משנים.', '`WHERE dish_id = 1`: **באילו שורות.** בלי `WHERE`, כל המנות יעלו 66.'],
          'UPDATE dishes SET price = 66 WHERE dish_id = 1;',
          dict(type='state', sql='SELECT (SELECT price FROM dishes WHERE dish_id = 1), (SELECT COUNT(*) FROM dishes WHERE price = 66), (SELECT price_paid FROM order_items WHERE item_id = 1)', rows=[['66', '1', '62']]),
          ['שלוש מילים: עדכנו, קבעו, איפה.', 'בלי המילה השלישית, הפקודה חלה על כל השורות.', 'הפקודה: `UPDATE dishes SET price = 66 WHERE dish_id = 1;`'],
          'הפסטה עולה 66. **והחשבון הישן לא השתנה:** בהזמנה 1201 נשאר `price_paid` של 62. בשביל זה שומרים את המחיר ששולם בכל שורה.',
          blank='___ dishes ___ price = 66 ___ dish_id = 1;', chips=['UPDATE', 'SET', 'WHERE', 'FROM', 'INTO'],
          miss='המחיר השתנה, אבל לא רק לפסטה. כנראה ש-WHERE חסר, וכל המנות עולות עכשיו 66. **↺ איפוס המשימה**, ונסו שוב.',
          solve=[('UPDATE dishes', 'בטבלת המנות.'), ('SET price = 66', 'המחיר החדש.'), ('WHERE dish_id = 1', 'רק הפסטה.')]),
        M('D2', 'הדג אזל',
          'שמונה וחצי בערב, והדג אזל. המטבח מסמן אותו כלא זמין, כדי שאף מלצר לא יקבל עליו הזמנה.',
          'השלימו את הפקודה שמסמנת את הדג כלא זמין. הריצו.',
          ['לא מוחקים את הדג: יש לו הזמנות מהעבר, והוא יחזור מחר.', 'משנים עמודה אחת: `available` הופך ל-`FALSE`.', 'אפשר לבחור את השורה גם לפי השם, `WHERE name = \'דג\'`, כי השם ייחודי.'],
          "UPDATE dishes SET available = FALSE WHERE name = 'דג';", dict(type='state', sql='SELECT name FROM dishes WHERE available = FALSE', rows=[['דג']]),
          ['זו שוב פקודת עדכון.', 'הערך החדש הוא ״לא נכון״, ובשורה של הדג בלבד.', "הפקודה: `UPDATE dishes SET available = FALSE WHERE name = 'דג';`"],
          'הדג מסומן כלא זמין. **ההיסטוריה שלו נשמרה,** ומחר מחזירים אותו בפקודה אחת.',
          blank="UPDATE dishes SET available = ___ WHERE name = ___;", chips=['FALSE', "'דג'", 'TRUE', "'פסטה'"],
          miss='משהו השתנה, אבל לא בדיוק השורה של הדג. **↺ איפוס המשימה**, ונסו שוב.',
          solve=[('SET available = FALSE', 'לא זמין.'), ("WHERE name = 'דג'", 'רק הדג.')]),
        M('D3', 'עמודה חדשה: קטגוריה',
          'אולאף רוצה לדעת כמה מכר מכל קטגוריה: עיקריות, ראשונות וקינוחים. בטבלת המנות אין עמודה כזאת.',
          'השלימו את הפקודה שמוסיפה לטבלת המנות עמודה `category`, טקסט של עד 20 תווים. הריצו.',
          ['`ALTER TABLE`: משנים טבלה שכבר קיימת, בלי למחוק את השורות שבה.', '`ADD COLUMN`: מוסיפים עמודה. בשורות הקיימות היא תהיה ריקה, `NULL`, עד שימלאו אותה.',
           'כל שינוי כזה הוא **בקשת שינוי** בפרויקט: מי ביקש, למה, ואיזו החלטה הוא משרת.'],
          'ALTER TABLE dishes ADD COLUMN category VARCHAR(20);', dict(type='state', sql="SELECT COUNT(*) FROM pragma_table_info('dishes') WHERE name = 'category'", rows=[['1']]),
          ['שתי מילים פותחות: ״שנו טבלה״.', 'אחרי שם הטבלה: ״הוסיפו עמודה״.', 'הפקודה: `ALTER TABLE dishes ADD COLUMN category VARCHAR(20);`'],
          'לטבלת המנות יש עמודה חדשה, ושש המנות לא נפגעו. **פתחו את dishes בעץ הטבלאות, וראו את category.**',
          blank='___ dishes ___ category VARCHAR(20);', chips=['ALTER TABLE', 'ADD COLUMN', 'CREATE TABLE', 'UPDATE'],
          solve=[('ALTER TABLE dishes', 'משנים את טבלת המנות.'), ('ADD COLUMN category VARCHAR(20)', 'מוסיפים עמודת טקסט.')]),
        M('D4', 'מוחקים שורה כפולה, ורק אותה',
          'אתי לחצה פעמיים על ״מרק״ בהזמנה 1204, ונוצרה שורה כפולה: שורה 9. המרק הוגש פעם אחת.',
          'השלימו את הפקודה שמוחקת את שורה 9 בלבד. הריצו.',
          ['`DELETE FROM order_items`: מאיזו טבלה מוחקים.', '`WHERE item_id = 9`: **איזו שורה.** בלי `WHERE`, נמחקות כל שורות ההזמנה של הביסטרו.',
           'הרגל טוב: לפני `DELETE`, מריצים `SELECT` עם אותו `WHERE`, ובודקים שחוזרות רק השורות שרוצים למחוק.'],
          'DELETE FROM order_items WHERE item_id = 9;', dict(type='state', sql='SELECT COUNT(*), (SELECT COUNT(*) FROM order_items WHERE item_id = 9) FROM order_items', rows=[['6', '0']]),
          ['פקודת מחיקה מתחילה ב״מחקו מתוך״.', 'הסינון הוא לפי המזהה הראשי של השורה, 9.', 'הפקודה: `DELETE FROM order_items WHERE item_id = 9;`'],
          'השורה הכפולה נמחקה, ושש השורות האחרות נשארו. **מזהה ראשי מאפשר למחוק בדיוק שורה אחת.**',
          blank='___ order_items ___ item_id = 9;', chips=['DELETE FROM', 'WHERE', 'UPDATE', 'SET'],
          pre='INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid) VALUES (9, 1204, 4, 1, 38);',
          miss='נמחקו יותר שורות ממה שצריך, או שורה 9 עדיין שם. **↺ איפוס המשימה**, ונסו שוב.',
          solve=[('DELETE FROM order_items', 'מוחקים משורות ההזמנה.'), ('WHERE item_id = 9', 'רק השורה הכפולה.')]),
        M('D5', 'למחוק מנה שיש לה היסטוריה?',
          'אולאף מוריד את הפסטה מהתפריט, ומבקש ״למחוק אותה מהמערכת״. אבל הפסטה מופיעה בהזמנות 1201, 1202 ו-1204.',
          'לחצו **📋 העתקת הפקודה**, הדביקו, הריצו, וקראו את ההודעה.',
          ['שורות ההזמנה מצביעות על הפסטה, דרך המפתח הזר. אם היא תימחק, הן יצביעו על כלום.', 'לכן המסד מסרב. **התיקון הנכון:** `UPDATE dishes SET available = FALSE`, כמו הדג ב-D2.'],
          'DELETE FROM dishes WHERE dish_id = 1;', dict(type='error', has='FOREIGN KEY'),
          ['הריצו את הפקודה כמו שהיא.', 'השגיאה צריכה להזכיר FOREIGN KEY.', 'הפקודה בכפתור ההעתקה.'],
          'המסד סירב למחוק מנה שיש לה היסטוריה. **ההחלטה הניהולית:** מסמנים אותה כלא זמינה, וההכנסות של החודשים הקודמים נשארות נכונות.',
          copy='DELETE FROM dishes WHERE dish_id = 1;', solve=[('DELETE FROM dishes WHERE dish_id = 1', 'מנסים למחוק את הפסטה.'), ('FOREIGN KEY', 'שורות הזמנה מצביעות עליה.')]),
    ]),
    dict(id='E', name='העמותה: עבודת הבית', start='empty', note='קובץ הפתיחה של עבודת הבית, עם שש מילים חסרות.', missions=[
        M('E1', 'משלימים את קובץ הפתיחה',
          'זה מסד הנתונים של עמותת ״יד שנייה״, מעבודת הבית. בקובץ חסרות שש מילים, מסומנות ___1___ עד ___6___.',
          'לחצו **📄 קובץ הפתיחה לעורך**. השלימו בעורך את שש המילים (חלק ו1 בדף העבודה), והריצו.',
          ['הקובץ נטען אל העורך, ולא רץ. כך אפשר לקרוא אותו קודם.', 'כל מילה חסרה היא כלל או מפתח שלמדנו: חובה, ברירת מחדל, מפתח זר, הפניה, בדיקה, ייחודיות.',
           'כל עוד יש בקובץ ___, המסד יחזיר שגיאה. זה סימן שעוד לא סיימתם.'],
          '', dict(type='tables', n=8, noblank=True),
          ['קראו כל שורה שיש בה ___, ושאלו: איזה כלל העמודה הזאת צריכה?', 'השוו לפקודות של הביסטרו, למשל בהגדרה של `orders` ושל `order_items`.', 'בעבודת הבית אין ״בנו לי״. אפשר לחזור לשקפים של מפגשים 2, 3 ו-4.'],
          'הקובץ רץ, ושמונה הטבלאות של העמותה נבנו. **עכשיו הריצו את השאילתה של ו4, וצלמו את המסך לבונוס.**', nobuild=True),
    ]),
    dict(id='F', name='השאלות של אולאף', start='week', note='שבוע שלם של הזמנות (נתונים בדויים), ושתים עשרה שאלות של מנהל.', missions=[
        M('F1', 'מי עובד בביסטרו?',
          'המסד טעון בשבוע שלם: שלוש משמרות, 16 הזמנות ו-29 שורות הזמנה. הנתונים בדויים, ונבנו לצורך הלימוד. לפני ששואלים מי לקח כמה הזמנות, נועה רוצה לראות מי בכלל עובד בביסטרו.',
          'השלימו את השאילתה שמחזירה את כל העמודות של טבלת המלצרים. הריצו.',
          ['שאילתה מתחילה ב-`SELECT`, ״בחרו״. היא קוראת שורות, ואינה משנה אף שורה.', 'הכוכבית `*` פירושה ״כל העמודות״.', 'המסד קורא קודם את `FROM`: מתוך איזו טבלה.'],
          'SELECT * FROM waiters;', dict(type='select', rows=[['17', 'יוסי', '050-0000017', '1'], ['23', 'יוסי', '054-0000023', '1'], ['26', 'דנה', '053-0000026', '1'], ['31', 'עומר', '052-0000031', '1'], ['35', 'מאיה', '058-0000035', '1']]),
          ['״כל העמודות״ בסימן אחד: הכוכבית.', 'אחריה: מתוך איזו טבלה.', 'השאילתה: `SELECT * FROM waiters;`'],
          'חמישה מלצרים. **שימו לב:** שני מלצרים בשם יוסי, ומאיה, שהתחילה ביום שישי. שניהם יחזרו בהמשך המסלול.',
          blank='SELECT ___ ___ waiters;', chips=['*', 'FROM', 'WHERE', 'orders'],
          solve=[('SELECT *', 'כל העמודות.'), ('FROM waiters', 'מתוך טבלת המלצרים.')]),
        M('F2', 'מנות מעל 60 ש״ח',
          'אולאף שוקל מבצע על המנות היקרות. הוא רוצה את המנות שעולות יותר מ-60 ש״ח.',
          'השלימו את התנאי, והריצו.',
          ['`WHERE` היא מסננת: כל שורה נבדקת, ורק שורה שהתנאי נכון לגביה נשארת.', 'מספר כותבים כמו שהוא, בלי גרשיים.', 'הטבלה עצמה לא משתנה. רק התוצאה קטנה.'],
          'SELECT name, price FROM dishes WHERE price > 60;', dict(type='select', rows=[['פסטה', '62'], ['דג', '96'], ['סטייק', '128']]),
          ['המילה שפותחת תנאי סינון.', '״יותר מ״ הוא הסימן `>`.', 'השאילתה: `SELECT name, price FROM dishes WHERE price > 60;`'],
          'שלוש מנות: פסטה, דג וסטייק. **WHERE עובד על שורות, SELECT עובד על עמודות.**',
          blank='SELECT name, price FROM dishes ___ price ___ 60;', chips=['WHERE', '>', '<', 'ORDER BY'],
          solve=[('WHERE', 'מכאן מתחיל הסינון.'), ('price > 60', 'רק מנות שמחירן גבוה מ-60.')]),
        M('F3', 'ההזמנה הפתוחה',
          'סוף הערב ביום שישי. אולאף רוצה לסגור את הקופה, ושואל אם נשארה הזמנה שעוד לא שולמה.',
          'השלימו את הערך בתנאי, והריצו.',
          ['טקסט כותבים בין גרשיים, בדיוק כפי שנשמר במסד.', 'בלי גרשיים, המסד חושב שהמילה היא שם של עמודה, ועוצר עם שגיאה.'],
          "SELECT order_id, table_no FROM orders WHERE status = 'ממתינה';", dict(type='select', rows=[['1216', '9']]),
          ['ההזמנה הפתוחה נמצאת במצב ״ממתינה״.', 'טקסט, ולכן בין גרשיים.', "השאילתה: `SELECT order_id, table_no FROM orders WHERE status = 'ממתינה';`"],
          'הזמנה אחת פתוחה: 1216, בשולחן 9. **שאלה 3 בלוח של אולאף נענתה.**',
          blank="SELECT order_id, table_no FROM orders WHERE status = ___;", chips=["'ממתינה'", "'שולמה'", 'ממתינה'],
          solve=[("status = 'ממתינה'", 'טקסט, בין גרשיים.')]),
        M('F4', 'ההערות למטבח',
          'הטבח רוצה רשימה של כל המנות שהגיעו עם הערה, כמו ״בלי בצל״.',
          'השלימו את התנאי, והריצו.',
          ['הערה שאין בה כלום נשמרת כ-NULL: ערך חסר. לא אפס, ולא רווח.', 'NULL אינו שווה לשום דבר. התנאי `note <> NULL` מחזיר אפס שורות, בלי שגיאה.', 'הדרך הנכונה: `IS NULL` ו-`IS NOT NULL`.'],
          'SELECT order_id, note FROM order_items WHERE note IS NOT NULL;', dict(type='select', rows=[['1201', 'בלי בצל'], ['1205', 'בלי סוכר'], ['1207', 'בלי שום'], ['1211', 'בלי בצל']]),
          ['עם ערך חסר לא משתמשים בסימן שוויון.', '״יש ערך״ כותבים בשתי מילים, לפני NULL.', 'השאילתה: `SELECT order_id, note FROM order_items WHERE note IS NOT NULL;`'],
          'ארבע הערות מתוך 29 שורות. **עם NULL כותבים IS, לא סימן שוויון.**',
          blank='SELECT order_id, note FROM order_items WHERE note ___ ___ NULL;', chips=['IS', 'NOT', '=', '<>'],
          solve=[('IS NOT NULL', 'רק שורות שיש בהן הערה.')]),
        M('F5', 'שלוש המנות היקרות',
          'אולאף מעצב שלט: שלוש המנות היקרות בתפריט, מהיקרה ביותר.',
          'השלימו את המיון ואת ההגבלה, והריצו.',
          ['`ORDER BY price` ממיין מהקטן לגדול. `DESC` הופך: מהגדול לקטן.', '`LIMIT` קובע כמה שורות לקחת מתחילת התוצאה.', 'בלי `ORDER BY` אין סדר מובטח, ו-LIMIT יחזיר ״שלוש שורות כלשהן״.'],
          'SELECT name, price FROM dishes ORDER BY price DESC LIMIT 3;', dict(type='select', rows=[['סטייק', '128'], ['דג', '96'], ['פסטה', '62']]),
          ['מהיקר לזול: מהגדול לקטן.', 'רק שלוש שורות.', 'השאילתה: `SELECT name, price FROM dishes ORDER BY price DESC LIMIT 3;`'],
          'סטייק, דג ופסטה. **הסדר נקבע רק כשמבקשים אותו.**',
          blank='SELECT name, price FROM dishes ORDER BY price ___ LIMIT ___;', chips=['DESC', '3', 'ASC', '1'],
          solve=[('ORDER BY price DESC', 'מהיקר לזול.'), ('LIMIT 3', 'שלוש השורות הראשונות.')]),
        M('F6', 'כמה הזמנות היו השבוע?',
          'שאלה 5 בלוח של אולאף. התשובה היא מספר אחד, לא רשימה.',
          'השלימו את פונקציית הסיכום, והריצו.',
          ['פונקציית סיכום מקבלת הרבה שורות, ומחזירה מספר אחד.', '`COUNT(*)` סופר שורות. כל הזמנה היא שורה בטבלת `orders`.'],
          'SELECT COUNT(*) FROM orders;', dict(type='select', rows=[['16']]),
          ['איזו פונקציה סופרת?', 'בתוך הסוגריים כוכבית: ״ספרו שורות״.', 'השאילתה: `SELECT COUNT(*) FROM orders;`'],
          '**16 הזמנות.** זה גם סכום הבקרה של כל שאלה על הזמנות: כל פירוק לפי מלצר או משמרת חייב להסתכם ל-16.',
          blank='SELECT ___(*) FROM orders;', chips=['COUNT', 'SUM', 'MAX'],
          solve=[('COUNT(*)', 'סופר את השורות.')]),
        M('F7', 'ההכנסה של השבוע',
          'שאלה 6 בלוח. בכל שורת הזמנה: כמות כפול המחיר ששולם. ואז מחברים את כל השורות.',
          'השלימו את החישוב, והריצו.',
          ['`quantity * price_paid` מחושב בכל שורה בנפרד.', '`SUM( )` מחבר את 29 התוצאות למספר אחד.', '`AS revenue` נותן שם לעמודה בתוצאה. הוא משנה רק את הכותרת.'],
          'SELECT SUM(quantity * price_paid) AS revenue FROM order_items;', dict(type='select', rows=[['2722']]),
          ['הפונקציה שמחברת.', 'כמות כפול המחיר ששולם.', 'השאילתה: `SELECT SUM(quantity * price_paid) AS revenue FROM order_items;`'],
          '**2,722 ש״ח בשבוע הזה.** כל פירוק של ההכנסה, לפי משמרת או לפי מלצר, חייב להסתכם לסכום הזה.',
          blank='SELECT ___(quantity * ___) AS revenue FROM order_items;', chips=['SUM', 'price_paid', 'COUNT', 'dish_id'],
          solve=[('quantity * price_paid', 'בכל שורה.'), ('SUM(...)', 'מחברים את כל השורות.')]),
        M('F8', 'כמה יצא מכל מנה?',
          'השף מתכנן את ההזמנות מהספקים לשבוע הבא. הוא צריך כמה יחידות יצאו מכל מנה.',
          'השלימו את הקיבוץ, והריצו.',
          ['`GROUP BY dish_id` מחלק את השורות לערימות: ערימה לכל מנה.', 'פונקציית הסיכום רצה על כל ערימה בנפרד, וכל ערימה הופכת לשורה אחת.', 'סופרים מנות ולא שורות, ולכן `SUM(quantity)`.'],
          'SELECT dish_id, SUM(quantity) FROM order_items GROUP BY dish_id;', dict(type='select', any=True, rows=[['1', '13'], ['2', '7'], ['3', '5'], ['4', '5'], ['5', '6'], ['6', '5']]),
          ['רוצים שורה לכל מנה.', 'מקבצים לפי המזהה של המנה.', 'השאילתה: `SELECT dish_id, SUM(quantity) FROM order_items GROUP BY dish_id;`'],
          'שש שורות, אחת לכל מנה שנמכרה. 13 פסטות בראש. **הכרובית (מנה 7) חסרה:** אף אחד לא הזמין אותה.',
          blank='SELECT dish_id, SUM(quantity) FROM order_items ___ ___;', chips=['GROUP BY', 'dish_id', 'ORDER BY', 'order_id'],
          solve=[('GROUP BY dish_id', 'ערימה לכל מנה.'), ('SUM(quantity)', 'כמה יחידות בכל ערימה.')]),
        M('F9', 'שמות ליד המספרים',
          'אולאף רוצה לתלות בחדר הצוות טבלה: כל מלצר, וכמה הזמנות לקח השבוע. השמות נמצאים בטבלת המלצרים.',
          'השלימו את הצירוף ואת הקיבוץ, והריצו.',
          ['`JOIN waiters ON ...` מצמיד לכל הזמנה את שורת המלצר שלה, לפי המפתח הזר.', '`orders.waiter_id` פירושו: העמודה waiter_id שבטבלת orders.',
           '**מקבצים לפי המזהה, ומציגים את השם.** אם נקבץ לפי השם, שני יוסי יתמזגו לערימה אחת של 9 הזמנות.'],
          'SELECT waiters.name, COUNT(*) FROM orders\nJOIN waiters ON orders.waiter_id = waiters.waiter_id\nGROUP BY waiters.waiter_id;',
          dict(type='select', any=True, rows=[['יוסי', '7'], ['יוסי', '2'], ['דנה', '5'], ['עומר', '2']]),
          ['המילה שמצמידה טבלה שנייה, והמילה שאחרי שם הטבלה.', 'מקבצים לפי המזהה הראשי של המלצר.', 'השאילתה מופיעה בשקף ״שמות ליד המספרים״ של מפגש 5.'],
          'ארבעה מלצרים, עם שמות. **שני יוסי נשארו נפרדים, כי קיבצנו לפי המזהה.** ומאיה? היא לא בתוצאה. זו המשימה הבאה.',
          blank='SELECT waiters.name, COUNT(*) FROM orders\n___ waiters ___ orders.waiter_id = waiters.waiter_id\nGROUP BY ___;', chips=['JOIN', 'ON', 'waiters.waiter_id', 'waiters.name', 'WHERE'],
          solve=[('JOIN waiters ON ...', 'לכל הזמנה, המלצר שלה.'), ('GROUP BY waiters.waiter_id', 'ערימה לכל מלצר, לפי המזהה.')]),
        M('F10', 'כל המלצרים, גם מאיה',
          'אולאף: ״אני רוצה לראות את כל המלצרים, גם מי שלא לקח הזמנה.״',
          'השלימו את הצירוף ואת מה שסופרים, והריצו.',
          ['ב-JOIN רגיל, שורה בלי התאמה נעלמת מהתוצאה. מאיה לא לקחה הזמנה, ולכן נעלמה.', '`LEFT JOIN` שומר כל שורה מהטבלה הראשונה. במקום ההזמנה החסרה: NULL.',
           '`COUNT(*)` היה נותן למאיה 1, כי יש לה שורה. `COUNT(orders.order_id)` מדלג על NULL, ונותן 0.'],
          'SELECT waiters.name, COUNT(orders.order_id) FROM waiters\nLEFT JOIN orders ON orders.waiter_id = waiters.waiter_id\nGROUP BY waiters.waiter_id;',
          dict(type='select', any=True, rows=[['יוסי', '7'], ['יוסי', '2'], ['דנה', '5'], ['עומר', '2'], ['מאיה', '0']]),
          ['סופרים עמודה מהטבלה השנייה, לא כוכבית.', 'צירוף ששומר את כל השורות של הטבלה הראשונה.', 'השאילתה מופיעה בשקף ״כל המלצרים, גם מי שלא לקח הזמנה״ של מפגש 5.'],
          'חמישה מלצרים, ולמאיה 0. **בדיקה:** `7 + 2 + 5 + 2 + 0 = 16`, כמו מספר ההזמנות.',
          blank='SELECT waiters.name, COUNT(___) FROM waiters\n___ orders ON orders.waiter_id = waiters.waiter_id\nGROUP BY waiters.waiter_id;', chips=['LEFT JOIN', 'orders.order_id', 'JOIN', '*'],
          solve=[('LEFT JOIN', 'כל המלצרים נשארים.'), ('COUNT(orders.order_id)', 'מאיה מקבלת 0, לא 1.')]),
        M('F11', 'הכנסה לכל משמרת',
          'שאלה 9 בלוח. הכסף בשורות ההזמנה, המשמרת בהזמנה, והתאריך בטבלת המשמרות. שלוש טבלאות.',
          'השלימו את הצירוף השני ואת הקיבוץ, והריצו.',
          ['מתחילים מהשורות, כי שם הכסף.', 'כל `JOIN` מוסיף טבלה אחת, לפי מפתח זר: שורה להזמנה, הזמנה למשמרת.', '**בדיקה:** סכום שלוש המשמרות חייב להיות 2,722.'],
          'SELECT shifts.shift_date, shifts.part, SUM(quantity * price_paid)\nFROM order_items\nJOIN orders ON order_items.order_id = orders.order_id\nJOIN shifts ON orders.shift_id = shifts.shift_id\nGROUP BY shifts.shift_id;',
          dict(type='select', any=True, rows=[['2026-11-26', 'ערב', '960'], ['2026-11-27', 'צהריים', '614'], ['2026-11-27', 'ערב', '1148']]),
          ['איזו טבלה מחזיקה את התאריך?', 'מקבצים לפי המזהה של המשמרת.', 'השאילתה מופיעה בשקף ״שלוש טבלאות בשאילתה אחת״ של מפגש 5.'],
          'שישי בערב הכניס הכי הרבה. **בדיקה:** `960 + 614 + 1,148 = 2,722`, בדיוק ההכנסה של השבוע.',
          blank='SELECT shifts.shift_date, shifts.part, SUM(quantity * price_paid)\nFROM order_items\nJOIN orders ON order_items.order_id = orders.order_id\nJOIN ___ ON orders.shift_id = shifts.shift_id\nGROUP BY ___;',
          chips=['shifts', 'shifts.shift_id', 'waiters', 'shifts.part'],
          solve=[('JOIN shifts', 'לכל הזמנה, המשמרת שלה.'), ('GROUP BY shifts.shift_id', 'ערימה לכל משמרת.')]),
        M('F12', 'הספירה הנכונה',
          'אולאף רוצה דוח אחד: לכל מלצר, כמה הזמנות וכמה כסף. הכסף בשורות ההזמנה, ולכן מצרפים גם אותן. אבל אז כל הזמנה מופיעה פעם אחת לכל מנה שלה.',
          'השלימו את הספירה כך שכל הזמנה תיספר פעם אחת, והריצו.',
          ['עם `COUNT(*)` הדוח הראה 11, 4, 10, 4: סך הכול 29, ובמסד יש רק 16 הזמנות. שורות הוכפלו.', '`COUNT(DISTINCT orders.order_id)` סופר מספרי הזמנה **שונים**.',
           'הכסף נסכם בשורות עצמן, ולכן ה-SUM נכון בלי תיקון.'],
          'SELECT waiters.name, COUNT(DISTINCT orders.order_id), SUM(quantity * price_paid)\nFROM orders\nJOIN waiters ON orders.waiter_id = waiters.waiter_id\nJOIN order_items ON order_items.order_id = orders.order_id\nGROUP BY waiters.waiter_id;',
          dict(type='select', any=True, rows=[['יוסי', '7', '948'], ['יוסי', '2', '384'], ['דנה', '5', '1090'], ['עומר', '2', '300']]),
          ['רוצים לספור כל ערך פעם אחת.', 'סופרים את מספר ההזמנה.', 'השאילתה מופיעה בשקף ״הדוח המשולב, עם הספירה הנכונה״ של מפגש 5.'],
          '**סכום בקרה:** `7 + 2 + 5 + 2 = 16` הזמנות, ו-`948 + 384 + 1,090 + 300 = 2,722` ש״ח. שני המספרים מתאימים.',
          blank='SELECT waiters.name, COUNT(___ ___), SUM(quantity * price_paid)\nFROM orders\nJOIN waiters ON orders.waiter_id = waiters.waiter_id\nJOIN order_items ON order_items.order_id = orders.order_id\nGROUP BY waiters.waiter_id;',
          chips=['DISTINCT', 'orders.order_id', '*', 'order_items.item_id'],
          solve=[('COUNT(DISTINCT orders.order_id)', 'כל הזמנה פעם אחת.'), ('SUM(quantity * price_paid)', 'הכסף, מהשורות.')]),
    ]),
]


# ------------------------------------------------------------------ check every mission in SQLite
exec(R('acts_l4.py'))
exec(R('acts_l5.py'))


def ACTM(a):
    """A short activation: the query opens in the editor, and each step is one specific action, checked on its result."""
    return dict(id=a['id'], title=a['title'], story=TX(a['why']), task='', explain=[], solution=a['steps'][-1]['sql'], check=dict(type='act'), hints=[], success=TX(a['done']),
                blank=None, chips=[], pre='', copy=None, miss='', solve=[], nobuild=True, open=a['open'], predict=TX(a['predict']),
                steps=[dict(do=TX(x['do']), sql=x['sql'], seen=TX(x['seen']), err=x.get('err'), must=x.get('must'), any='ORDER BY' not in x['sql']) for x in a['steps']])


TRACKS.append(dict(id='G', name='הפעלות מפגש 4', start='week', act=True, note='הפעלות קצרות על השבוע של הביסטרו: מריצים, משנים דבר אחד, ומריצים שוב.', missions=[ACTM(a) for a in ACTS4]))
TRACKS.append(dict(id='H', name='הפעלות מפגש 5', start='week', act=True, note='הפעלות קצרות של מפגש 5: קיבוץ, צירופים, החשבונית, השאילתה של עוזר ה-AI, ובדיקת קבלה לאריח. מריצים, משנים דבר אחד, ומריצים שוב.', missions=[ACTM(a) for a in ACTS5]))


def norm(v):
    if v is None: return 'NULL'
    if isinstance(v, float) and v.is_integer(): return str(int(v))
    return str(v)


def verify():
    for t in TRACKS:
        con = sqlite3.connect(':memory:'); con.execute('PRAGMA foreign_keys = ON')
        if t['start'] in ('bistro', 'week'): con.executescript(BISTRO)
        if t['start'] == 'week': con.executescript(SQL_WEEK)
        for m in t['missions']:
            c = m['check']
            if m.get('steps'):
                ac = sqlite3.connect(':memory:'); ac.executescript(BISTRO); ac.executescript(SQL_WEEK); prev = '-'
                assert m['open'].replace('\n', ' ').find(m['steps'][0]['sql'].replace('\n', ' ')) >= 0, m['id']
                for k, st in enumerate(m['steps']):
                    try:
                        got = [[norm(v) for v in r] for r in ac.execute(st['sql']).fetchall()]; err = None
                    except sqlite3.Error as e:
                        got, err = None, str(e)
                    if st['err']: assert err and st['err'] in err, (m['id'], k, err)
                    else: assert err is None, (m['id'], k, err)
                    assert st['must'] or got != prev, (m['id'], k, 'same result as the step before')
                    if st['must']: assert st['must'] in st['sql'], (m['id'], k)
                    st['rows'] = got; prev = got
                continue
            if m['pre']: con.executescript(m['pre'])
            if m['nobuild']: continue
            if m['blank']:
                # the chips must be able to fill every blank, in order, to the solution
                s, ch = m['blank'], list(m['chips'])
                for _ in range(s.count('___')):
                    ok = False
                    for x in ch:
                        cand = s.replace('___', x, 1)
                        if m['solution'].startswith(cand.split('___')[0]):
                            s, ok = cand, True; ch.remove(x); break
                    assert ok, (m['id'], 'chips cannot complete', s)
                assert s == m['solution'], (m['id'], s)
            if m['copy']: assert m['copy'] == m['solution'], m['id']
            if m['solution'] == LOAD:
                con.close(); con = sqlite3.connect(':memory:'); con.execute('PRAGMA foreign_keys = ON'); con.executescript(BISTRO)
                n = con.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table'").fetchone()[0]
                assert n == c['n'], (m['id'], n); continue
            if c['type'] == 'error':
                try:
                    con.executescript(m['solution']); raise AssertionError(m['id'] + ' should fail')
                except sqlite3.Error as e:
                    assert c['has'] in str(e), (m['id'], str(e))
                continue
            if c['type'] == 'select':
                got = [[norm(v) for v in r] for r in con.execute(m['solution']).fetchall()]
                assert (sorted(got) == sorted(c['rows'])) if c.get('any') else got == c['rows'], (m['id'], got)
                continue
            con.executescript(m['solution'])
            if c['type'] == 'state':
                got = [[norm(v) for v in r] for r in con.execute(c['sql']).fetchall()]
                assert got == c['rows'], (m['id'], got)
    print('missions verified:', sum(len(t['missions']) for t in TRACKS))


verify()

# ------------------------------------------------------------------ the page
CSS = r'''
*{box-sizing:border-box}html,body{margin:0}body{font-family:Rubik,Heebo,Arial,sans-serif;background:#f6f2ea;color:#16213a;font-size:16px}
button{font-family:inherit;cursor:pointer;border:0}
.top{display:flex;align-items:center;gap:14px;padding:10px 18px;background:#0f1b33;color:#fff;flex-wrap:wrap}
.top .brand{display:flex;align-items:center;gap:10px;margin-left:auto}.top .brand b{font-size:19px}.top .brand small{display:block;color:#aeb9d6;font-size:12.5px}
.top .brand .lg{font-size:30px}
.tb{display:flex;gap:6px;flex-wrap:wrap}
.tb button{background:#1b2d55;color:#fff;border-radius:9px;padding:7px 11px;font-size:14.5px;font-weight:600;border:1px solid #2d4373}
.tb button:hover{background:#27417a}.tb button.pri{background:#1f9d6b;border-color:#1f9d6b}
.tb button.hl{box-shadow:0 0 0 3px #ffd37a;animation:pulse 1.2s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 6px rgba(255,211,122,.35)}}
.wrap{display:grid;grid-template-columns:400px minmax(0,1fr);gap:14px;padding:14px 18px;height:calc(100vh - 62px);min-height:620px}
.guide{background:#fff;border-radius:16px;box-shadow:0 2px 0 #e4dccd;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.tracks{display:flex;flex-wrap:wrap;gap:5px;padding:10px 12px 6px;border-bottom:1px solid #eee4d3}
.tracks button{background:#f1ece0;border-radius:8px;padding:5px 9px;font-size:13.5px;font-weight:600;color:#2a3858}
.tracks button.on{background:#0f1b33;color:#fff}
.tracks button .tp{font-size:11.5px;opacity:.75;margin-right:4px}
.mlist{display:flex;gap:5px;flex-wrap:wrap;padding:8px 12px;border-bottom:1px solid #eee4d3;align-items:center}
.mlist .tn{font-size:13px;color:#5d6a86;width:100%;margin-bottom:2px}
.mlist button{min-width:38px;height:30px;border-radius:8px;background:#f2f5fc;border:2px solid #d6deef;font-weight:700;font-size:13.5px;color:#2a3858}
.mlist button.on{border-color:#e8960c;background:#fff3d6}.mlist button.ok{background:#e3f7ee;border-color:#1f9d6b;color:#0f5c3f}.mlist button.skip{background:#efecff;border-color:#7b6cd9;color:#4a3aa8}
.prog{height:6px;background:#eee4d3;margin:0 12px 2px;border-radius:4px;overflow:hidden}.prog i{display:block;height:100%;background:#1f9d6b;width:0;transition:width .4s}
.card{padding:12px 16px;overflow:auto;flex:1;min-height:0}
.card h2{margin:4px 0 8px;font-size:20px}.card h2 small{display:block;font-size:13px;color:#ff6a4d;font-weight:700;margin-bottom:2px}
.sec{border-radius:12px;padding:9px 12px;margin:8px 0;font-size:15.5px;line-height:1.5}
.sec>b:first-child{display:block;font-size:13.5px;margin-bottom:2px}
.story{background:#fff7ea;border-right:5px solid #e8960c}.task{background:#eef4ff;border-right:5px solid #2f6fd6}
.expl{background:#f5f8f6;border-right:5px solid #1f9d6b}.expl ol{margin:4px 0 0;padding-right:20px}.expl li{margin:4px 0}.expl li.new{animation:fin .4s}
@keyframes fin{from{opacity:0;transform:translateY(5px)}}
.more{background:none;color:#0f7a58;font-weight:700;font-size:14px;padding:2px 0}
.acts{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}
.acts button{border-radius:9px;padding:7px 11px;font-size:14.5px;font-weight:700;background:#1b2d55;color:#fff}
.acts button.g{background:#f1ece0;color:#1b2d55}.acts button.cp{background:#2f6fd6}
.chips{display:flex;flex-wrap:wrap;gap:6px;direction:ltr;background:#f8f6f0;border-radius:10px;padding:8px;margin:6px 0}
.chips:empty{display:none}
.chip{font-family:Menlo,Consolas,monospace;font-size:14.5px;font-weight:700;padding:6px 10px;border-radius:8px;background:#1b2d55;color:#fff;box-shadow:0 2px 0 #0d1833;cursor:grab}
.chip.used{opacity:.25}
.hints{margin:4px 0}.hint{background:#fff3d6;border-radius:10px;padding:7px 11px;margin:5px 0;font-size:15px;animation:fin .4s}
.hint b{color:#b36b00}
.fb{border-radius:12px;padding:10px 12px;margin:8px 0;font-size:15.5px;line-height:1.5;background:#f1ece0;min-height:42px}
.fb.good{background:#e3f7ee;color:#0f5c3f}.fb.wrong{background:#fde8e8;color:#8f1d20}.fb.half{background:#fff3d6}
.fb .nx{display:inline-block;margin-top:8px;background:#1f9d6b;color:#fff;border-radius:9px;padding:6px 12px;font-weight:700;font-size:14.5px}
.solve{background:#efecff;border-radius:12px;padding:8px 12px;margin:8px 0;font-size:15px}
.solve table{border-collapse:collapse;width:100%}.solve td{padding:4px 6px;border-bottom:1px solid #ddd6ff;vertical-align:top}
.solve td:first-child{direction:ltr;text-align:left;font-family:Menlo,Consolas,monospace;font-size:13.5px;white-space:pre-wrap;width:55%}
code{font-family:Menlo,Consolas,monospace;font-size:.9em;background:#eef1f7;border-radius:5px;padding:0 4px;direction:ltr;unicode-bidi:isolate}
.n{direction:ltr;unicode-bidi:isolate}
.tool{display:grid;grid-template-columns:minmax(0,1fr) 230px;grid-template-rows:auto minmax(0,1fr);gap:10px;min-height:0;direction:ltr}
.edw{grid-column:1;grid-row:1;background:#fff;border-radius:14px;box-shadow:0 2px 0 #e4dccd;overflow:hidden;display:flex;flex-direction:column}
.edbar{display:flex;align-items:center;gap:8px;padding:6px 10px;background:#eef1f7;border-bottom:1px solid #dde3ef;direction:rtl}
.edbar .tab{font-weight:800;font-size:14px;color:#1b2d55;background:#fff;border-radius:7px 7px 0 0;padding:4px 12px;margin-bottom:-7px;border:1px solid #dde3ef;border-bottom:0}
.edbar .run{background:#1f9d6b;color:#fff;border-radius:9px;padding:6px 16px;font-weight:800;font-size:15px;margin-right:auto}
.edbar small{color:#5d6a86;font-size:12.5px}
.ed{position:relative;height:250px;display:flex;font:15px/1.6 Menlo,Consolas,monospace}
.gut{width:40px;background:#f6f7fb;color:#9aa3b8;text-align:right;padding:8px 6px 8px 0;overflow:hidden;user-select:none;white-space:pre;border-right:1px solid #e4e8f2}
.area{position:relative;flex:1;overflow:hidden}
.area pre,.area textarea{position:absolute;inset:0;margin:0;padding:8px 10px;font:inherit;white-space:pre-wrap;word-break:break-word;overflow:auto;tab-size:2}
.area pre{color:#16213a;pointer-events:none}
.area textarea{color:transparent;caret-color:#16213a;background:transparent;border:0;resize:none;outline:none}
.area textarea::selection{background:rgba(47,111,214,.25)}
.k{color:#1d4fa8;font-weight:800}.s{color:#b3541e}.d{color:#0b7a6e;font-weight:700}.c{color:#8a93aa;font-style:italic}.bl{background:#ffd37a;color:#7a4a00;border-radius:3px;font-weight:800}
.out{grid-column:1;grid-row:2;background:#fff;border-radius:14px;box-shadow:0 2px 0 #e4dccd;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.outbar{display:flex;gap:10px;align-items:center;padding:6px 10px;background:#eef1f7;border-bottom:1px solid #dde3ef;direction:rtl;font-size:14px;font-weight:700;color:#1b2d55}
.outbar span{font-weight:400;color:#5d6a86}
.log{direction:rtl;padding:6px 10px;border-bottom:1px solid #eef1f7;max-height:150px;overflow:auto}
.msg{font-size:14.5px;padding:5px 8px;border-radius:8px;margin:3px 0}.msg.ok{background:#e3f7ee;color:#0f5c3f}.msg.err{background:#fde8e8;color:#8f1d20}.msg.inf{background:#eef4ff;color:#1b3f8a}
.msg .en{display:block;direction:ltr;text-align:left;font-family:Menlo,Consolas,monospace;font-size:13px;opacity:.85}
.grid{overflow:auto;flex:1;min-height:0}
.grid table{border-collapse:collapse;font-size:14.5px;min-width:100%}
.grid th{position:sticky;top:0;background:#f6f7fb;font-family:Menlo,Consolas,monospace;font-size:13.5px;text-align:left;padding:6px 10px;border-bottom:2px solid #dde3ef;white-space:nowrap}
.grid td{padding:5px 10px;border-bottom:1px solid #eef1f7;text-align:left;white-space:nowrap}
.grid td.nul{color:#9aa3b8;font-style:italic}.grid td.num{font-family:Menlo,Consolas,monospace}
.grid td.he{text-align:right;direction:rtl}
.grid .rn{color:#9aa3b8;font-size:12.5px;width:28px}
.empty{color:#9aa3b8;padding:18px;text-align:center;direction:rtl}
.tree{grid-column:2;grid-row:1 / span 2;background:#fff;border-radius:14px;box-shadow:0 2px 0 #e4dccd;overflow:auto;padding:8px 10px}
.tree h3{margin:2px 0 6px;font-size:14px;direction:rtl;color:#1b2d55}
.tt{margin:3px 0}.tt>div{display:flex;align-items:center;gap:4px;cursor:pointer;padding:3px 4px;border-radius:6px;font-family:Menlo,Consolas,monospace;font-size:14px;font-weight:700}
.tt>div:hover{background:#f2f5fc}.tt>div small{margin-left:auto;color:#5d6a86;font-weight:400;font-family:Rubik,sans-serif;font-size:12px}
.tt .eye{background:none;font-size:13px;padding:0 2px}
.tt ul{list-style:none;margin:0 0 4px;padding:0 0 0 18px;font-family:Menlo,Consolas,monospace;font-size:12.5px;color:#2a3858}
.tt li{padding:1px 0}.tt li i{color:#8a93aa;font-style:normal}
.tree .none{color:#9aa3b8;font-size:13.5px;direction:rtl}
.tip{direction:rtl;font-size:12.5px;color:#5d6a86;margin-top:10px;border-top:1px solid #eef1f7;padding-top:6px;line-height:1.45}
.toast{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);background:#0f1b33;color:#fff;padding:9px 16px;border-radius:10px;font-size:15px;opacity:0;transition:opacity .3s;pointer-events:none;z-index:9}
.toast.on{opacity:1}
.loading{position:fixed;inset:0;background:rgba(246,242,234,.92);display:flex;align-items:center;justify-content:center;font-size:20px;z-index:10}
.pred{background:#f4efff;border-right:5px solid #7b6cd9}
.asteps{list-style:none;margin:8px 0;padding:0;display:flex;flex-direction:column;gap:7px}
.asteps li{display:flex;gap:9px;align-items:flex-start;border:2px solid #e4dccd;border-radius:12px;padding:7px 10px;background:#fff;font-size:15.5px;line-height:1.45}
.asteps li .ano{flex:none;width:26px;height:26px;border-radius:50%;background:#c9cfdd;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:14px}
.asteps li.on{border-color:#e8960c;background:#fff7ea}.asteps li.on .ano{background:#e8960c}
.asteps li.ok{border-color:#1f9d6b;background:#f3fbf7}.asteps li.ok .ano{background:#1f9d6b}
.asteps .seen{margin:4px 0 0;color:#0f5c3f;font-size:14.5px}
.fb .nx.bk{background:#1b2d55;margin-right:6px}
body.embed .top .tb,body.embed .tracks{display:none}
@media (max-width:1050px){.wrap{grid-template-columns:1fr;height:auto}.guide{max-height:none}.tool{grid-template-columns:1fr;grid-template-rows:auto auto auto}.tree{grid-column:1;grid-row:3}.out{min-height:260px}}
'''

JS = r'''
const T=window.__TRACKS,BISTRO=window.__BISTRO,WEEK=window.__WEEK||'',AMUTA=window.__AMUTA,LOAD='LOAD:bistro';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const KEY='technion-sql-lab-v1';let ST={done:{},cur:'A1'};try{ST=Object.assign(ST,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(ST))}catch(e){}};
let SQL=null,db=null,fromFile=false,fails=0,hintN=0,explN=1,AK=0;
const EMBED=new URLSearchParams(location.search).has('embed');if(EMBED)document.body.classList.add('embed');
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const toast=t=>{const e=$('#toast');e.textContent=t;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),2200);};
const ALL=[];T.forEach(t=>t.missions.forEach((m,i)=>ALL.push(Object.assign(m,{track:t,idx:i}))));
const byId=id=>ALL.find(m=>m.id===id)||ALL[0];
/* ---------- editor ---------- */
const ta=$('#sql'),pre=$('#hl'),gut=$('#gut');
const KW=new Set('SELECT FROM WHERE INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE PRIMARY KEY FOREIGN REFERENCES NOT NULL UNIQUE CHECK DEFAULT INTEGER VARCHAR TEXT DECIMAL BOOLEAN DATE TIMESTAMP TRUE FALSE JOIN ON AND OR AS ORDER BY GROUP SUM COUNT AVG MIN MAX ALTER ADD COLUMN DROP IN PRAGMA DESC ASC LIMIT IS LIKE DISTINCT HAVING LEFT INNER'.split(' '));
function hl(src){let o='';const re=/(--[^\n]*)|('(?:[^']|'')*'?)|(___\d*_*)|\b([A-Za-z_]+)\b|\b(\d+(?:\.\d+)?)\b/g;let p=0,m;
 while((m=re.exec(src))){o+=esc(src.slice(p,m.index));const t=m[0];
  if(m[1])o+='<span class="c">'+esc(t)+'</span>';else if(m[2])o+='<span class="s">'+esc(t)+'</span>';else if(m[3])o+='<span class="bl">'+esc(t)+'</span>';
  else if(m[4])o+=KW.has(t.toUpperCase())?'<span class="k">'+esc(t)+'</span>':esc(t);else o+='<span class="d">'+t+'</span>';p=re.lastIndex;}
 return o+esc(src.slice(p))+'\n';}
function upd(){pre.innerHTML=hl(ta.value);const n=ta.value.split('\n').length;gut.textContent=Array.from({length:n},(_,i)=>i+1).join('\n');pre.scrollTop=ta.scrollTop;gut.scrollTop=ta.scrollTop;}
ta.addEventListener('input',upd);ta.addEventListener('scroll',()=>{pre.scrollTop=ta.scrollTop;gut.scrollTop=ta.scrollTop;});
ta.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();run();}
 else if(e.key==='Tab'){e.preventDefault();const s=ta.selectionStart;ta.setRangeText('  ',s,ta.selectionEnd,'end');upd();}});
const setEd=(t)=>{ta.value=t;ta.setSelectionRange(t.length,t.length);upd();};
/* ---------- database ---------- */
function newDb(){if(db)db.close();db=new SQL.Database();db.run('PRAGMA foreign_keys = ON;');fromFile=false;tree();}
const fmt=v=>v===null?'NULL':(v instanceof Uint8Array?'(blob)':String(v));
function exec(src){const out={log:[],last:null,err:null,k:0};
 try{for(const s of db.iterateStatements(src)){out.k++;const q=s.getSQL().trim();const cols=s.getColumnNames();const rows=[];while(s.step())rows.push(s.get().map(fmt));s.free();
   out.log.push({q,cols,rows,ch:db.getRowsModified()});if(cols.length)out.last={cols,rows};}}
 catch(e){out.err=String(e&&e.message||e);}
 tree();return out;}
const q1=(sql)=>{try{const r=db.exec(sql);return r.length?r[0].values.map(x=>x.map(fmt)):[]}catch(e){return null}};
const ntab=()=>{const r=q1("SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'");return r?+r[0][0]:0;};
function heErr(e){let m;
 if((m=e.match(/NOT NULL constraint failed: (\w+)\.(\w+)/)))return 'השומר בכניסה: העמודה '+m[2]+' בטבלה '+m[1]+' היא חובה (NOT NULL), והיא לא קיבלה ערך. השורה לא נשמרה.';
 if((m=e.match(/UNIQUE constraint failed: ([\w.,\s]+)/)))return 'כבר יש שורה עם אותו ערך ב-'+m[1]+'. מזהה ראשי, או כלל UNIQUE, אינם מאפשרים כפילות.';
 if(/FOREIGN KEY constraint failed/.test(e))return 'מפתח זר: השורה מצביעה על שורה שאינה קיימת בטבלה האחרת, או שמנסים למחוק שורה שאחרות מצביעות עליה.';
 if((m=e.match(/CHECK constraint failed: (.+)/)))return 'הערך אינו עומד בכלל הבדיקה (CHECK): '+m[1]+'.';
 if((m=e.match(/no such table: (\S+)/)))return 'אין במסד טבלה בשם '+m[1]+'. בדקו את האיות, או שהטבלה עוד לא נוצרה. אולי צריך לטעון את המסד?';
 if((m=e.match(/no such column: (\S+)/)))return 'אין עמודה בשם '+m[1]+'. בדקו את האיות בעץ הטבלאות.';
 if((m=e.match(/table (\w+) already exists/)))return 'הטבלה '+m[1]+' כבר קיימת. כדי להתחיל מחדש: ״↺ איפוס המשימה״.';
 if((m=e.match(/(\d+) values for (\d+) columns/)))return 'מספר הערכים ('+m[1]+') שונה ממספר העמודות ('+m[2]+'). ערך אחד לכל עמודה.';
 if((m=e.match(/near "([^"]*)": syntax error/)))return (m[1]==='___'||/^_+\d*_*$/.test(m[1])?'בעורך עדיין יש משבצת ריקה, ___. השלימו אותה, ורק אז הריצו.':'המסד לא הבין את הפקודה ליד '+m[1]+'. בדקו: פסיק בין עמודות, גרשיים סביב טקסט, סוגריים שנסגרו, ונקודה-פסיק בסוף.');
 if(/incomplete input/.test(e))return 'הפקודה נקטעה באמצע: חסר סוגר, או גרש שסוגר טקסט.';
 return 'המסד החזיר שגיאה.';}
function kindMsg(l){const w=(l.q.match(/^\s*(\w+)(?:\s+(\w+))?(?:\s+(\w+))?/)||[]).map(x=>(x||'').toUpperCase());const nm=(l.q.match(/^\s*(?:CREATE|ALTER|DROP)\s+TABLE\s+(\w+)/i)||[])[1];
 if(l.cols.length)return l.rows.length+' שורות חזרו';
 switch(w[1]){case 'INSERT':return 'נוספו '+l.ch+' שורות';case 'UPDATE':return 'עודכנו '+l.ch+' שורות';case 'DELETE':return 'נמחקו '+l.ch+' שורות';
  case 'CREATE':return 'הטבלה '+(nm||'')+' נוצרה';case 'ALTER':return 'הטבלה '+(nm||'')+' שונתה';case 'DROP':return 'הטבלה '+(nm||'')+' נמחקה';case 'PRAGMA':return 'הגדרה הופעלה';default:return 'בוצע';}}
function show(out,label){const lg=$('#log');lg.innerHTML='';
 const many=out.log.length>6;const L=many?out.log.slice(-3):out.log;
 if(many)lg.innerHTML+='<div class="msg inf">✔ רצו '+out.log.length+' פקודות. שלוש האחרונות:</div>';
 L.forEach(l=>{lg.innerHTML+='<div class="msg ok">✔ '+esc(kindMsg(l))+'<span class="en">'+esc(l.q.split('\n')[0].slice(0,90))+'</span></div>';});
 if(out.err)lg.innerHTML+='<div class="msg err">✘ '+esc(heErr(out.err))+(out.k>1||out.log.length?' (בפקודה מספר '+(out.log.length+1)+')':'')+'<span class="en">Error: '+esc(out.err)+'</span></div>';
 if(!out.log.length&&!out.err)lg.innerHTML='<div class="msg inf">העורך ריק. כתבו או הדביקו פקודה.</div>';
 grid(out.last,label);}
function grid(r,label){const g=$('#grid');$('#gcount').textContent=r?(r.rows.length+' שורות'):'';
 if(!r){g.innerHTML='<div class="empty">תוצאה של שאילתה (SELECT) תופיע כאן, כטבלה.</div>';return;}
 const he=/[֐-׿]/;
 g.innerHTML='<table><tr><th class="rn">#</th>'+r.cols.map(c=>'<th>'+esc(c)+'</th>').join('')+'</tr>'+r.rows.map((x,i)=>'<tr><td class="rn">'+(i+1)+'</td>'+x.map(v=>'<td class="'+(v==='NULL'?'nul':/^-?\d+(\.\d+)?$/.test(v)?'num':he.test(v)?'he':'')+'">'+esc(v)+'</td>').join('')+'</tr>').join('')+'</table>';}
const OPEN=new Set();
function tree(){const t=$('#tlist');const tabs=q1("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY rowid")||[];
 if(!tabs.length){t.innerHTML='<div class="none">המסד ריק. לחצו ״📥 טעינת מסד הביסטרו״, או פתחו קובץ.</div>';return;}
 t.innerHTML=tabs.map(([n])=>{const c=(q1('SELECT COUNT(*) FROM "'+n+'"')||[[0]])[0][0];const op=OPEN.has(n);
  let ul='';if(op){const cols=q1("SELECT name, type, pk FROM pragma_table_info('"+n+"')")||[];const fk=new Set((q1("SELECT \"from\" FROM pragma_foreign_key_list('"+n+"')")||[]).map(x=>x[0]));
   ul='<ul>'+cols.map(([cn,ty,pk])=>'<li>'+(+pk?'🔑 ':fk.has(cn)?'🔗 ':'· ')+esc(cn)+' <i>'+esc(ty)+'</i></li>').join('')+'</ul>';}
  return '<div class="tt" data-t="'+esc(n)+'"><div><span>'+(op?'▾':'▸')+' '+esc(n)+'</span><small>'+c+' שורות</small><button class="eye" title="הצגת הנתונים">👁</button></div>'+ul+'</div>';}).join('');}
$('#tlist').addEventListener('click',e=>{const tt=e.target.closest('.tt');if(!tt)return;const n=tt.dataset.t;
 if(e.target.closest('.eye')){const r=exec('SELECT * FROM "'+n+'" LIMIT 200;');show(r);toast('הנתונים של '+n);return;}
 if(OPEN.has(n))OPEN.delete(n);else OPEN.add(n);tree();});
/* ---------- run ---------- */
function run(){if(!db)return;const sel=ta.value.slice(ta.selectionStart,ta.selectionEnd);const src=sel.trim()?sel:ta.value;
 const out=exec(src);show(out);check(out);}
$('#run').addEventListener('click',run);
/* ---------- toolbar ---------- */
function load(){newDb();const o=exec(BISTRO);show({log:[],last:null,err:o.err});$('#log').innerHTML='<div class="msg ok">✔ מסד הביסטרו נטען: '+ntab()+' טבלאות. פתחו טבלה בעץ, או הריצו שאילתה.</div>';check({log:[],last:null,err:o.err,action:'load'});}
$('#bLoad').addEventListener('click',load);
$('#bNew').addEventListener('click',()=>{newDb();$('#log').innerHTML='<div class="msg inf">נפתח מסד ריק. שום טבלה עוד לא קיימת.</div>';grid(null);});
$('#bOpen').addEventListener('click',()=>$('#file').click());
$('#file').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;const r=new FileReader();r.onload=()=>{setEd(String(r.result));fromFile=true;$('#log').innerHTML='<div class="msg inf">הקובץ '+esc(f.name)+' נטען אל העורך. קראו אותו, ולחצו ״▶ הרצה״.</div>';toast('הקובץ בעורך. עכשיו ▶ הרצה');};r.readAsText(f,'utf-8');e.target.value='';});
$('#bPaste').addEventListener('click',async()=>{try{const t=await navigator.clipboard.readText();if(!t){toast('הלוח ריק');return;}ta.focus();ta.setRangeText(t,ta.selectionStart,ta.selectionEnd,'end');upd();toast('הודבק בעורך');}catch(e){ta.focus();toast('הדפדפן לא מאפשר. לחצו בעורך, ואז Ctrl+V');}});
$('#bCopy').addEventListener('click',()=>copyText(ta.value,'כל העורך הועתק'));
function copyText(t,msg){(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>toast(msg)).catch(()=>{const x=document.createElement('textarea');x.value=t;document.body.appendChild(x);x.select();document.execCommand('copy');x.remove();toast(msg);});}
const lit=v=>v===null?'NULL':typeof v==='number'?String(v):"'"+String(v).replace(/'/g,"''")+"'";
function dump(){const tabs=db.exec("SELECT name, sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY rowid");if(!tabs.length)return '';
 let o='-- מסד שיוצא ממעבדת ה-SQL של הקורס\n-- פותחים בכל כלי SQL ומריצים, או טוענים במעבדה: ״📂 פתיחת קובץ״, ואז ״▶ הרצה״.\n\nPRAGMA foreign_keys = ON;\n\n';
 tabs[0].values.forEach(([n,s])=>{o+=s+';\n\n';});
 tabs[0].values.forEach(([n])=>{const r=db.exec('SELECT * FROM "'+n+'"');if(!r.length)return;const c=r[0].columns.join(', ');r[0].values.forEach(v=>{o+='INSERT INTO '+n+' ('+c+') VALUES ('+v.map(lit).join(', ')+');\n';});o+='\n';});return o;}
function download(name,text){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove();},500);}
$('#bExport').addEventListener('click',()=>{const t=dump();if(!t){toast('המסד ריק, אין מה לייצא');return;}download('bistro.sql',t);$('#log').innerHTML='<div class="msg ok">✔ הקובץ bistro.sql נשמר, לרוב בתיקיית ההורדות. אפשר לפתוח אותו בכל עורך טקסט.</div>';});
$('#bSave').addEventListener('click',()=>{if(!ta.value.trim()){toast('העורך ריק');return;}download('my_query.sql',ta.value);toast('העורך נשמר כקובץ my_query.sql');});
/* ---------- missions ---------- */
const cur=()=>byId(ST.cur);
function rebuild(m){newDb();const t=m.track;if(t.start==='bistro'||t.start==='week')exec(BISTRO);if(t.start==='week')exec(WEEK);
 for(const p of t.missions){if(p===m)break;if(p.pre)exec(p.pre);if(p.nobuild)continue;if(p.solution===LOAD){newDb();exec(BISTRO);continue;}if(p.check.type!=='error')exec(p.solution);}
 if(m.pre)exec(m.pre);tree();}
function same(a,b,any){if(!a||a.length!==b.length)return false;const A=a.map(r=>JSON.stringify(r)),B=b.map(r=>JSON.stringify(r));if(any){A.sort();B.sort();}return A.every((x,i)=>x===B[i]);}
function say(cls,html){const f=$('#fb');f.className='fb '+(cls||'');f.innerHTML=html;}
const CHEER=['יפה מאוד!','מצוין!','בדיוק כך!','כל הכבוד!','עבודה טובה!'];
function check(out){const m=cur();if(!m)return;if(m.steps){checkAct(m,out);return;}const c=m.check;let ok=false,why='';
 if(c.type==='error'){ok=!!(out.err&&out.err.includes(c.has));if(!ok)why=out.err?'המסד סירב, אבל מסיבה אחרת: '+heErr(out.err):(out.action?'':'הפקודה עברה בלי שגיאה. במשימה הזאת מצפים שהמסד יסרב. ודאו שהרצתם את הפקודה של המשימה כמו שהיא.');}
 else if(c.type==='tables'){ok=!out.err&&ntab()===c.n&&(!c.file||fromFile)&&(!c.noblank||!/___/.test(ta.value));
  if(!ok&&c.file&&ntab()===c.n&&!fromFile)why='המסד טעון, אבל במשימה הזאת בונים אותו מתוך קובץ: ייצוא, מסד ריק, פתיחת קובץ, ואז הרצה.';
  else if(!ok&&out.err)why=heErr(out.err);}
 else if(out.err){why=heErr(out.err);}
 else if(c.type==='select'){const L=out.last;ok=!!L&&same(L.rows,c.rows,c.any);if(!ok)why=!L?'הפקודה רצה, אבל לא החזירה טבלה. במשימה הזאת מריצים שאילתה, SELECT.':'השאילתה רצה והחזירה '+L.rows.length+' שורות, אבל לא את מה שהמשימה מבקשת'+(L.rows.length!==c.rows.length?' (מצפים ל-'+c.rows.length+')':'')+'. השוו לשלד, או בקשו רמז.';}
 else if(c.type==='state'){ok=same(q1(c.sql),c.rows);if(!ok)why=m.miss||'הפקודה רצה, אבל המסד עוד לא במצב שהמשימה מבקשת. בדקו בעץ הטבלאות, או בקשו רמז.';}
 if(ok){fails=0;const was=ST.done[m.id];ST.done[m.id]='ok';save();marks();
  say('good','<b>🎉 '+CHEER[Object.keys(ST.done).length%CHEER.length]+'</b> '+m.success+(nextOf(m)?'<br><button class="nx" id="nx">למשימה הבאה: '+esc(nextOf(m).title)+' ←</button>':'<br><b>סיימתם את המסלול.</b> בחרו מסלול אחר למעלה.'));
  const nx=$('#nx');if(nx)nx.addEventListener('click',()=>go(nextOf(m).id,false));}
 else if(why&&!(out.action&&c.type!=='tables')){fails++;say('wrong','<b>'+(fails===1?'עוד לא, וזה בסדר גמור.':'ממשיכים לנסות.')+'</b> '+why+(fails===2?' <br>אפשר ללחוץ ״💡 רמז״.':fails>=3&&!m.nobuild?' <br>אפשר גם ״🛠️ בנו לי״, ולקרוא את ההסבר.':''));}}
const nextOf=m=>m.track.missions[m.idx+1]||null;
/* ---------- short activations (tracks G and H) ---------- */
const BACK=()=>EMBED?'<button class="nx bk" id="bk">⟵ חזרה למצגת</button>':'';
function renderAct(m){AK=0;fails=0;marks();
 $('#card').innerHTML='<h2><small>הפעלה '+m.id+' · '+(m.idx+1)+' מתוך '+m.track.missions.length+'</small>'+esc(m.title)+'</h2>'
 +'<div class="sec story"><b>🏪 למה</b>'+m.story+'</div><div class="sec pred"><b>🤔 לפני שמריצים</b>'+m.predict+'</div>'
 +'<ol class="asteps" id="asteps">'+m.steps.map((s,i)=>'<li><span class="ano">'+(i+1)+'</span><div><b>'+s.do+'</b><p class="seen" hidden>👁 '+s.seen+'</p></div></li>').join('')+'</ol>'
 +'<div class="acts"><button class="g" id="aShow">👀 הראו לי את הצעד</button><button class="g" id="aReset">↺ מההתחלה</button></div>'
 +'<div class="fb" id="fb">'+(ST.done[m.id]==='ok'?'✔ כבר עשיתם את ההפעלה הזאת. אפשר שוב: ':'')+'השאילתה כבר בעורך. התחילו בצעד 1: <b>▶ הרצה</b>, מעל העורך.</div>';
 actMark(m);
 $('#aShow').addEventListener('click',()=>{const s=m.steps[Math.min(AK,m.steps.length-1)];const k=m.open.indexOf(s.sql);
  if(k>0){setEd(m.open);ta.focus();ta.setSelectionRange(k,k+s.sql.length);say('half','<b>סימנתי את החלק בעורך.</b> עכשיו ״▶ הרצה״: רק החלק המסומן ירוץ.');}
  else{setEd(s.sql);say('half','<b>הצעד בעורך.</b> השוו למה שכתבתם, ולחצו ״▶ הרצה״.');}});
 $('#aReset').addEventListener('click',()=>go(m.id,true));}
function actMark(m){$$('#asteps li').forEach((li,i)=>{li.className=i<AK?'ok':i===AK?'on':'';li.querySelector('.seen').hidden=i>=AK;});}
function checkAct(m,out){if(AK>=m.steps.length){say('good','<b>✔ ההפעלה הושלמה.</b> '+m.success+(nextOf(m)?'<br><button class="nx" id="nx">להפעלה הבאה: '+esc(nextOf(m).title)+' ←</button>':'')+BACK());wire(m);return;}
 const s=m.steps[AK],L=out.last;
 const ok=s.err?!!(out.err&&out.err.includes(s.err)):(!out.err&&!!L&&same(L.rows,s.rows,s.any)&&(!s.must||ta.value.toUpperCase().includes(s.must.toUpperCase())));
 if(ok){fails=0;AK++;actMark(m);
  if(AK>=m.steps.length){ST.done[m.id]='ok';save();marks();
   say('good','<b>🎉 '+CHEER[Object.keys(ST.done).length%CHEER.length]+'</b> '+s.seen+'<br><b>השורה התחתונה:</b> '+m.success+(nextOf(m)?'<br><button class="nx" id="nx">להפעלה הבאה: '+esc(nextOf(m).title)+' ←</button>':'')+BACK());wire(m);}
  else say('good','<b>✔ '+(s.err?'בדיוק את זה רצינו לראות.':'נכון.')+'</b> '+s.seen+'<br><b>צעד '+(AK+1)+':</b> '+m.steps[AK].do);return;}
 fails++;const j=m.steps.findIndex((p,i)=>i<AK&&!p.err&&!out.err&&L&&same(L.rows,p.rows,p.any));
 if(j>=0)say('half','זו התוצאה של צעד '+(j+1)+'. <b>עכשיו צעד '+(AK+1)+':</b> '+s.do);
 else if(out.err&&!s.err)say('wrong','<b>המסד החזיר שגיאה.</b> '+heErr(out.err)+'<br>בדקו את השינוי'+(fails>=2?', או ״👀 הראו לי את הצעד״.':'.'));
 else say('wrong','<b>עוד לא.</b> בצעד '+(AK+1)+': '+s.do+(fails>=2?'<br>אפשר ״👀 הראו לי את הצעד״.':''));}
function wire(m){const nx=$('#nx');if(nx)nx.addEventListener('click',()=>go(nextOf(m).id,true));const bk=$('#bk');if(bk)bk.addEventListener('click',()=>parent.postMessage({envClose:true},'*'));}
function marks(){const m=cur();$('#mlist').innerHTML='<div class="tn">'+esc(m.track.note)+'</div>'+m.track.missions.map(x=>'<button data-m="'+x.id+'" class="'+(x.id===m.id?'on ':'')+(ST.done[x.id]||'')+'">'+x.id+'</button>').join('');
 $$('#tracks button').forEach(b=>b.classList.toggle('on',b.dataset.t===m.track.id));
 const n=ALL.filter(x=>ST.done[x.id]).length;$('#prog i').style.width=(100*n/ALL.length)+'%';$('#prog').title=n+' מתוך '+ALL.length+' משימות';
 $$('#tracks button').forEach(b=>{const t=T.find(t=>t.id===b.dataset.t);const d=t.missions.filter(x=>ST.done[x.id]).length;b.querySelector('.tp').textContent=d+'/'+t.missions.length;});}
function render(){const m=cur();explN=1;hintN=0;fails=0;if(m.steps){renderAct(m);return;}
 const ex=m.explain.map((x,i)=>'<li'+(i?' hidden':'')+'>'+x+'</li>').join('');
 $('#card').innerHTML='<h2><small>משימה '+m.id+' · '+(m.idx+1)+' מתוך '+m.track.missions.length+' · '+esc(m.track.name)+'</small>'+esc(m.title)+'</h2>'
 +'<div class="sec story"><b>🏪 למה זה חשוב לביסטרו</b>'+m.story+'</div>'
 +'<div class="sec task"><b>🎯 מה עושים</b>'+m.task+'</div>'
 +'<div class="sec expl"><b>📖 איך זה עובד, צעד אחר צעד</b><ol id="expl">'+ex+'</ol>'+(m.explain.length>1?'<button class="more" id="more">עוד צעד ←</button>':'')+'</div>'
 +'<div class="acts">'+(m.copy?'<button class="cp" id="aCopy">📋 העתקת הפקודה</button>':'')+(m.id==='E1'?'<button class="cp" id="aStarter">📄 קובץ הפתיחה לעורך</button>':'')
 +(m.blank?'<button id="aBlank">🧩 שלד להשלמה</button>':'')+'<button class="g" id="aHint">💡 רמז</button>'+(m.nobuild?'':'<button class="g" id="aBuild">🛠️ בנו לי</button><button class="g" id="aSkip">⏭️ דלגו</button>')+'<button class="g" id="aReset">↺ איפוס המשימה</button></div>'
 +'<div class="chips" id="chips"></div><div class="hints" id="hints"></div><div id="solve"></div><div class="fb" id="fb">'+(ST.done[m.id]==='ok'?'✔ כבר פתרתם את המשימה הזאת. אפשר לפתור שוב, או להמשיך.':'כשתריצו, אבדוק את התוצאה ואגיד לכם מה יצא.')+'</div>';
 const mo=$('#more');if(mo)mo.addEventListener('click',()=>{const li=$$('#expl li');if(explN<li.length){li[explN].hidden=false;li[explN].classList.add('new');explN++;}if(explN>=li.length)mo.remove();});
 if(m.copy)$('#aCopy').addEventListener('click',()=>copyText(m.copy,'הפקודה הועתקה. עכשיו הדביקו בעורך'));
 if(m.id==='E1')$('#aStarter').addEventListener('click',()=>{newDb();setEd(AMUTA);fromFile=true;toast('קובץ הפתיחה בעורך');$('#log').innerHTML='<div class="msg inf">קובץ הפתיחה של העמותה נטען אל העורך. המשבצות המסומנות בצהוב הן המילים החסרות.</div>';});
 if(m.blank)$('#aBlank').addEventListener('click',()=>{setEd(m.blank);$('#chips').innerHTML=m.chips.map(c=>'<button class="chip" draggable="true" data-c="'+esc(c)+'">'+esc(c)+'</button>').join('');say('half','<b>השלד בעורך.</b> כל ___ היא משבצת. לחצו על קובייה, או גררו אותה אל העורך: היא תיכנס למשבצת הריקה הראשונה.');});
 $('#aHint').addEventListener('click',()=>{if(hintN>=m.hints.length){toast('אין עוד רמזים. נסו ״🛠️ בנו לי״');return;}$('#hints').innerHTML+='<div class="hint"><b>💡 רמז '+(hintN+1)+' מתוך '+m.hints.length+':</b> '+m.hints[hintN]+'</div>';hintN++;});
 if(!m.nobuild){$('#aBuild').addEventListener('click',()=>{if(m.solution===LOAD){$('#solve').innerHTML=solveT(m);flash(m);return;}setEd(m.solution);$('#solve').innerHTML=solveT(m);say('half','<b>הפקודה בעורך.</b> קראו אותה לפי ההסבר, ואז לחצו ״▶ הרצה״.');});
  $('#aSkip').addEventListener('click',()=>{if(m.solution===LOAD){newDb();exec(BISTRO);}else if(m.check.type!=='error')exec(m.solution);ST.done[m.id]=ST.done[m.id]==='ok'?'ok':'skip';save();const n=nextOf(m);toast('דילגתם. המסד עודכן כאילו המשימה בוצעה');if(n)go(n.id,false);else{marks();render();}});}
 $('#aReset').addEventListener('click',()=>{rebuild(m);setEd('-- '+m.id+'. '+m.title+'\n');grid(null);$('#log').innerHTML='<div class="msg inf">המסד חזר למצב של תחילת המשימה.</div>';say('','המשימה התחילה מחדש. בהצלחה.');});
 marks();}
const solveT=m=>'<div class="solve"><b>🛠️ כך זה נבנה:</b><table>'+m.solve.map(([a,b])=>'<tr><td>'+esc(a)+'</td><td>'+b+'</td></tr>').join('')+'</table></div>';
function flash(m){const ids=m.id==='A4'?['bExport','bNew','bOpen']:['bLoad'];ids.forEach(i=>{$('#'+i).classList.add('hl');setTimeout(()=>$('#'+i).classList.remove('hl'),6000);});}
function go(id,rb){ST.cur=id;save();const m=cur();if(rb)rebuild(m);setEd(m.open!=null?m.open:(m.id==='E1'?'':'-- '+m.id+'. '+m.title+'\n'));grid(null);$('#log').innerHTML='<div class="msg inf">משימה '+m.id+': '+esc(m.title)+'.'+(rb?' המסד הוכן לתחילת המשימה.':'')+'</div>';render();history.replaceState(null,'','?m='+id+(EMBED?'&embed=1':''));}
$('#tracks').innerHTML=T.map(t=>'<button data-t="'+t.id+'">'+t.id+'. '+esc(t.name)+'<span class="tp"></span></button>').join('');
$('#tracks').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const t=T.find(t=>t.id===b.dataset.t);const m=t.missions.find(x=>!ST.done[x.id])||t.missions[0];go(m.id,true);});
$('#mlist').addEventListener('click',e=>{const b=e.target.closest('button');if(b)go(b.dataset.m,true);});
/* chips: click or drag into the first empty blank */
function fill(c){const i=ta.value.search(/___\d*_*/);if(i<0){toast('אין עוד משבצות ריקות. עכשיו ▶ הרצה');return false;}const m=ta.value.slice(i).match(/^___\d*_*/)[0];ta.value=ta.value.slice(0,i)+c+ta.value.slice(i+m.length);upd();
 if(!/___/.test(ta.value))say('half','<b>כל המשבצות מלאות.</b> לחצו ״▶ הרצה״, ותראו אם המסד מסכים.');return true;}
$('#guide').addEventListener('click',e=>{const c=e.target.closest('.chip');if(c){if(fill(c.dataset.c))c.classList.add('used');}});
$('#guide').addEventListener('dragstart',e=>{const c=e.target.closest('.chip');if(c){e.dataTransfer.setData('text/x-chip',c.dataset.c);window.__chip=c;}});
ta.addEventListener('dragover',e=>{if(window.__chip)e.preventDefault();});
ta.addEventListener('drop',e=>{if(!window.__chip)return;e.preventDefault();if(fill(window.__chip.dataset.c))window.__chip.classList.add('used');window.__chip=null;});
document.addEventListener('dragend',()=>{window.__chip=null;});
/* ---------- start ---------- */
initSqlJs({locateFile:f=>f}).then(S=>{SQL=S;$('#loading').remove();const p=new URLSearchParams(location.search).get('m');if(p&&ALL.some(m=>m.id===p))ST.cur=p;go(cur().id,true);window.__lab={exec,check,db:()=>db,go,run,setEd,ST};})
 .catch(e=>{$('#loading').textContent='לא הצלחנו לטעון את מנוע ה-SQL. נסו לרענן את הדף, או דפדפן אחר (Chrome, Edge, Firefox).';});
'''

page = f'''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>מעבדת SQL · {COURSE}</title>
<style>{R('shell/fonts.css')}{CSS}</style></head><body>
<div class="loading" id="loading">טוענים את מנוע ה-SQL</div>
<header class="top"><div class="brand"><span class="lg">🧪</span><div><b>מעבדת SQL · ביסטרו אולאף</b><small>{COURSE} · {INST} · מסד SQLite אמיתי, שרץ בדפדפן שלכם בלבד</small></div></div>
<div class="tb"><button class="pri" id="bLoad">📥 טעינת מסד הביסטרו</button><button id="bOpen">📂 פתיחת קובץ</button><button id="bPaste">📋 הדבקה</button><button id="bCopy">📄 העתקת העורך</button>
<button id="bSave">💾 שמירת העורך כקובץ</button><button id="bExport">💾 ייצוא המסד לקובץ</button><button id="bNew">🗑️ מסד ריק</button></div>
<input type="file" id="file" accept=".sql,.txt,text/plain" hidden></header>
<div class="wrap">
<aside class="guide" id="guide"><div class="tracks" id="tracks"></div><div class="mlist" id="mlist"></div><div class="prog" id="prog"><i></i></div><div class="card" id="card"></div></aside>
<main class="tool">
<section class="edw"><div class="edbar"><span class="tab">SQL</span><small>Ctrl+Enter מריץ. אם מסמנים חלק מהטקסט, רק הוא רץ.</small><button class="run" id="run">▶ הרצה</button></div>
<div class="ed"><div class="gut" id="gut">1</div><div class="area"><pre id="hl" aria-hidden="true"></pre><textarea id="sql" spellcheck="false" dir="ltr" aria-label="עורך SQL"></textarea></div></div></section>
<section class="out"><div class="outbar">תוצאה <span id="gcount"></span></div><div class="log" id="log"></div><div class="grid" id="grid"></div></section>
<aside class="tree"><h3>עץ הטבלאות</h3><div id="tlist"></div><div class="tip">🔑 מזהה ראשי · 🔗 מפתח זר · 👁 הצגת הנתונים. לחיצה על שם טבלה פותחת את העמודות שלה.</div></aside>
</main></div><div class="toast" id="toast"></div>
<script>window.__TRACKS={json.dumps(TRACKS, ensure_ascii=False)};window.__BISTRO={json.dumps(BISTRO, ensure_ascii=False)};window.__WEEK={json.dumps(SQL_WEEK, ensure_ascii=False)};window.__AMUTA={json.dumps(AMUTA_STARTER, ensure_ascii=False)};</script>
<script src="sql-wasm.js"></script>
<script>{JS}</script>
</body></html>
'''
for bad in ('—', '־', '–', '…'):
    assert bad not in page.replace(R('shell/fonts.css'), ''), 'forbidden character ' + bad
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(page)
print('lab written', len(page), 'bytes;', 'tracks', len(TRACKS))
