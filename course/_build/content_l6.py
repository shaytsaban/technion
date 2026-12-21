# Meeting 6 (DRAFT, 21.12.2026). Part 1 re-teaches transactions: meeting 5 part 6 did not land with the class (Shay, 21.12.2026).
# Order of the re-teach, one idea at a time: the problem (every command is saved at once), the idea (a private draft with two buttons),
# the three words (BEGIN, COMMIT, ROLLBACK), who sees what in four scenarios (tables computed on a real database with two connections),
# who decides, practice. The rest of the meeting (from the screen to a work plan) is not built yet.
import sqlite3 as _sq3, tempfile as _tf
LMETA = dict(date='', draft=True, title='שלם או כלום, בשלושה צעדים',
             h1=('שלם או כלום,', 'בשלושה צעדים'),
             sub='חוזרים לאט על עסקאות, כי זה הנושא שעוד לא ברור. קודם הבעיה, אחר כך תמונה של טיוטה פרטית עם שני כפתורים, ורק אחר כך שלוש המילים: BEGIN, COMMIT ו-ROLLBACK. ארבעה תרחישים בטבלאות מראים מי רואה מה, ובסוף מתרגלים.',
             cover='חזרה על עסקאות: מה קורה כשכל פקודה נשמרת מיד, טיוטה פרטית עם שני כפתורים, BEGIN, COMMIT ו-ROLLBACK, ארבעה תרחישים של מי רואה מה, ומי מחליט.',
             next_h='מדרישה לתוכנית עבודה',
             next_t='המסך של אולאף מתפרק למשימות: מה נכנס לגרסה הראשונה ומה מחכה, סדר עבודה ותלויות, ובדיקות קבלה.')
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, ארבעת התרחישים בטבלאות, הפעילויות עם התשובות, ומילון המושגים.'
SUMMARY_FIGS = {'t-draft': 'הטיוטה של דנה: ההזמנה נשארת בטיוטה עד שהיא נשלחת למטבח, כולה ביחד.', 't-sC': 'הטעות: COMMIT אחרי כישלון שומר חצי הזמנה.'}
exec(R('content_bistro.py'))
exec(R('content_g2.py'))
exec(R('content_g4.py'))
exec(R('content_g5.py'))
exec(R('content_g6.py'))
GL_LESSON = ['autocommit', 'begin', 'tx', 'commit', 'rollback']
W = WEEK()
_OK = lambda t: f'<div class="dmsg">✔ {TX(t)}</div>'


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


exec(R('content_l6a.py'))
exec(R('ltrfix.py'))
