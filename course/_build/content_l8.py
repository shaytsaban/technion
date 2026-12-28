# Meeting 8 (FIRST DRAFT, undated; written on 23.12.2026 as meeting 7, moved here on 29.12.2026 at the request of Shay). One story: the restaurant is closed, and the bookings keep coming. A database moves from the computer under the bar
# to the cloud, a click on a phone becomes a row, two diners want the last table, a stranger asks for the whole list, and the site goes live.
# Everything a database answers on these slides is computed by SQLite at build time (data_l8.py). The live page is lab/site.html (build_envs.py).
LMETA = dict(date='', draft=True, title='האתר ער, והמסד הלך לישון',
             h1=('האתר ער,', 'והמסד הלך לישון'),
             sub='שבת, 23:10. ארבעה שרתים דולקים, והמסד במחשב כבוי מתחת לבר. היום הוא עובר לענן, לחיצה בטלפון של סועדת הופכת לשולחן שמור, והזמנת השולחנות עולה לאוויר.',
             cover='מסד בענן וגיבוי שנבדק, טבלת הזמנות עם כללים, טעינת נתונים מקובץ, הדרך מהלחיצה לשורה, שני סועדים ושולחן אחד, מפתחות והרשאות, ועלייה לאוויר.',
             next_h='312 הודעות נכנסו. אחת לא יכולה לחכות.',
             next_t='הסועדים כותבים עכשיו הודעות חופשיות, 312 בחודש, ואף אחד לא מספיק לקרוא. במפגש 9 מודל שפה קורא, ממיין ומעביר לאדם הנכון.')
LMETA['cover_meta'] = '**טיוטה ראשונית.** כל ההגדרות והדוגמאות, כל פקודה עם התוצאה שלה, הפעילויות עם התשובות, ומילון המושגים.'
SUMMARY_FIGS = {'a-move': 'המסד עובר מהמחשב שמתחת לבר לענן, והאתר מקבל תשובה גם כשהביסטרו סגור.', 'c-kin': 'מהלחיצה לשורה ובחזרה: חמש תחנות.'}
THREAD_L = ['לצאת מהבר', 'מסד בענן', 'מלחיצה לשורה', 'השולחן האחרון', 'הדלת', 'לאוויר']
exec(R('content_bistro.py'))
exec(R('content_g2.py')); exec(R('content_g4.py')); exec(R('content_g5.py')); exec(R('content_g6.py')); exec(R('content_g8.py')); T_8 = dict(G); exec(R('content_g7b.py')); G.update({k: T_8[k] for k in ('server', 'race')})
exec(R('weblib.py')); exec(R('envlib.py')); exec(R('data_l8.py'))
W = WEEK()
exec(R('txlib.py'))
exec(R('pen6.py')); exec(R('toons7.py'), _TNS); exec(R('toons8.py'), _TNS)
BASE7 = SETUP('dining_tables') + '\n' + RES_ALL
GL_LESSON = ['cloud', 'backup', 'restore', 'rpo', 'rto', 'csv', 'staging', 'control', 'index', 'client', 'server', 'api', 'request', 'json', 'status', 'valid', 'race', 'idem', 'tx', 'commit', 'rollback', 'pubkey', 'secret', 'rls', 'minim', 'testenv', 'prod', 'monitor']
for _f in 'abcdef':
    exec(R(f'content_l8{_f}.py'))
exec(R('marks8.py'))
exec(R('ltrfix.py'))
