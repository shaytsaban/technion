# Meeting 6 (DRAFT, 21.12.2026). Rebuilt as a business story after Shay's note (boring and repetitive). Part 1 closes transactions: meeting 5 part 6 did not land with the class (Shay, 21.12.2026).
# Order of the re-teach, one idea at a time: the problem (every command is saved at once), the idea (a private draft with two buttons),
# the three words (BEGIN, COMMIT, ROLLBACK), who sees what in four scenarios (tables computed on a real database with two connections),
# who decides, practice. Part 2 is one story: 15 working days, 43 days of requests.
import sqlite3 as _sq3, tempfile as _tf
LMETA = dict(date='28.12.2026', draft=False, title='לאן נעלם הדג?',
             h1=('לאן נעלם', 'הדג?'),
             sub='שולחן 4 הזמין פסטה, סלט ודג, והגיעה רק הפסטה. לאולאף יש ערב גדול בעוד 15 ימי עבודה, ורשימת בקשות של 43. מה נכנס, מה מחכה, באיזה סדר, איך יודעים שזה עובד, ומה עושים כשזה לא.',
             cover='COMMIT ו-ROLLBACK שלב אחר שלב, ואחר כך מבקשה לתוכנית עבודה: גרסה ראשונה, משימות ותלויות, המסלול הקריטי, שינוי באמצע, בדיקות קבלה, החלטת עלייה לאוויר ותוכנית גיבוי.',
             next_h='מה קורה כשכולם לוחצים ״שלח״ יחד?',
             next_t='שלושה כלים לערב עמוס: טריגר (Trigger), פעולה שהמסד מפעיל בעצמו כשמשהו קורה. פרוצדורה (Stored Procedure), כמה פקודות ששמורות במסד בשם אחד. מאזן עומסים (Load Balancer), שמחלק את הפניות בין כמה שרתים.')
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, הסיפור עם הטבלאות, הפעילויות עם התשובות, ומילון המושגים.'
SUMMARY_FIGS = {}
THREAD_L = ['COMMIT ו-ROLLBACK', 'לבחור', 'לתכנן', 'שינוי', 'להוכיח ולעלות', 'התוצר']
exec(R('content_bistro.py'))
exec(R('content_g2.py'))
exec(R('content_g4.py'))
exec(R('content_g5.py'))
exec(R('content_g6.py'))
GL_LESSON = ['autocommit', 'begin', 'tx', 'commit', 'rollback', 'mvp', 'task', 'dep', 'critical', 'buffer', 'creep', 'accept', 'acctest', 'trace', 'gonogo', 'fallback', 'stake', 'pert', 'float', 'risk', 'change', 'edge', 'retro']
W = WEEK()
_OK = lambda t: f'<div class="dmsg">✔ {TX(t)}</div>'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


exec(R('envlib.py'))
exec(R('pen6.py'))
exec(R('content_l6a.py'))
exec(R('content_l6b.py'))
exec(R('content_l6c.py'))
exec(R('content_l6d.py'))
exec(R('content_l6e.py'))
exec(R('content_l6f.py'))
if os.path.exists(os.path.join(H, 'marks6.py')): exec(R('marks6.py'))
exec(R('ltrfix.py'))
