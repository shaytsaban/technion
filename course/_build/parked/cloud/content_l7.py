# Meeting 7 (DRAFT, undated). One story: the restaurant is closed, and the bookings keep coming. A database moves from the computer under the bar
# to the cloud, a click on a phone becomes a row, two diners want the last table, a stranger asks for the whole list, and the site goes live.
# Everything a database answers on these slides is computed by SQLite at build time (data_l7.py). The live page is lab/site.html (build_envs.py).
LMETA = dict(date='', draft=True, title='ממסד בענן למוצר שעובד',
             h1=('הביסטרו סגור,', 'וההזמנות נכנסות'),
             sub='הטלפון בביסטרו מצלצל, ואין מי שיענה. היום המסד עובר לענן, לחיצה בטלפון של סועדת הופכת לשורה בטבלה, ומערכת ההזמנות עולה לאוויר.',
             cover='מסד בענן וגיבוי שנבדק, טבלת הזמנות עם כללים, טעינת נתונים מקובץ, הדרך מהלחיצה לשורה, שני סועדים ושולחן אחד, מפתחות והרשאות, ועלייה לאוויר.',
             next_h='בינה מלאכותית בתוך המערכת',
             next_t='הסועדים כותבים עכשיו הודעות חופשיות, 312 בחודש, ואף אחד לא מספיק לקרוא. במפגש 8 מודל שפה קורא, ממיין ומעביר לאדם הנכון.')
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל פקודה עם התוצאה שלה, הפעילויות עם התשובות, ומילון המושגים.'
SUMMARY_FIGS = {'a-move': 'המסד עובר מהמחשב שמתחת לבר לענן, וגם הסועדת בבית מגיעה אליו.', 'c-kin': 'מהלחיצה לשורה ובחזרה: חמש תחנות.', 'd-kin': 'מרוץ: שניהם בדקו, שניהם ראו שולחן פנוי, ושניהם כתבו.'}
THREAD_L = ['לצאת מהבר', 'מסד בענן', 'מלחיצה לשורה', 'השולחן האחרון', 'הדלת', 'לאוויר']
exec(R('content_bistro.py'))
exec(R('content_g2.py')); exec(R('content_g4.py')); exec(R('content_g5.py')); exec(R('content_g6.py')); exec(R('content_g7.py'))
exec(R('weblib.py')); exec(R('envlib.py')); exec(R('data_l7.py'))
W = WEEK()
exec(R('txlib.py'))
BASE7 = SETUP('dining_tables') + '\n' + RES_ALL
GL_LESSON = ['cloud', 'backup', 'restore', 'rpo', 'rto', 'csv', 'staging', 'control', 'index', 'client', 'server', 'api', 'request', 'json', 'status', 'valid', 'race', 'idem', 'tx', 'commit', 'rollback', 'pubkey', 'secret', 'rls', 'minim', 'testenv', 'prod', 'monitor']
for _f in 'abcdef':
    exec(R(f'content_l7{_f}.py'))
exec(R('ltrfix.py'))
