# Meeting 7 (28.12.2026, Shay: triggers, procedures and a load balancer, as practical as possible, in the spirit of meeting 6; hand drawn comics, biting and relevant humour, no repeated exercises).
# One evening, one fish. Every SQL statement on a slide runs on a real PostgreSQL (pgcheck.py builds the list, pgcheck.mjs runs it). The first draft (a database in the cloud) is now meeting 8.
LMETA = dict(date='', draft=True, title='נשאר דג אחד, ושלושה לחצו ״שלח״',
             h1=('נשאר דג אחד,', 'ושלושה לחצו ״שלח״'),
             sub='יום חמישי, 20:47. לידיה, האתר וחברת המשלוחים מזמינים את אותו דג באותה שנייה. מי מעדכן את המלאי, מי עוצר את השלישי, ומה קורה כשאלף איש נכנסים יחד.',
             cover='טריגר, כלל, פרוצדורה ומאזן עומסים: מה כל אחד עושה, איך קוראים אותו, איך בודקים שהוא עובד, ואיך מבקשים אותו ממפתח או מעוזר AI.',
             next_h='אולאף מכבה את האור. והאתר?',
             next_t='ארבעה שרתים דולקים, והמסד במחשב שמתחת לבר. במפגש 8 הוא עובר לענן, מקבל גיבוי שנבדק והרשאות, ואפשר לשמור שולחן גם כשהביסטרו סגור.')
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, הקוד שורה אחר שורה, הפעילויות עם התשובות, כרטיסי האפיון, ומילון המושגים.'
SUMMARY_FIGS = {}
THREAD_L = ['טריגר', 'הדג האחרון', 'פרוצדורה', 'מאזן עומסים', 'הערב כולו', 'התוצר']
exec(R('content_bistro.py'))
for _f in ('content_g2.py', 'content_g4.py', 'content_g5.py', 'content_g6.py', 'content_g8.py', 'content_g7b.py'): exec(R(_f))
GL_LESSON = ['postgres', 'supabase', 'trigger', 'event', 'neww', 'oldd', 'plfunc', 'auditlog', 'race', 'constraint', 'rollback', 'procedure', 'param', 'callx', 'sqlfunc', 'migration', 'definer', 'rpc', 'server', 'loadb', 'scaleout', 'rrobin', 'leastc', 'health', 'sticky', 'stateless', 'nplus', 'rolling', 'replica', 'webhook']
exec(R('weblib.py'))
exec(R('txlib.py'))
exec(R('data_rush.py'))
exec(R('envlib.py'))
exec(R('pen6.py'))
exec(R('toons7.py'), _TNS)
exec(R('toons8.py'), _TNS)
SQLKW |= set('TRIGGER AFTER BEFORE EACH ROW FOR EXECUTE FUNCTION PROCEDURE CALL RETURNS LANGUAGE CONSTRAINT RETURN BEGIN END GRANT TO IF THEN'.split())

_LTR7 = 'dir="ltr" style="display:block;direction:ltr;unicode-bidi:isolate;text-align:left;white-space:pre-wrap"'
if MODE == 'pdf':   # the summary: code keeps its lines and its direction, a handwritten sum is one left to right line of its own
    CODE = lambda t, cls='': f'<pre class="kc7" {_LTR7}>{_html.escape(t)}</pre>'
    _hw7 = HW
    HW = lambda t, *a, **k: (f'<p class="hwp" dir="ltr" style="direction:ltr;text-align:right;margin:0 0 .6mm">{_html.escape(t.replace("|", " "))}</p>' if '=' in t else _hw7(t, *a, **k))


def KF(rows, lw=640, n0=1, cls=''):
    """Code beside what it says. rows: (code, colour g|b|o|r|k, one handwritten word, the meaning). The code is there from the start, one meaning a click."""
    if MODE == 'pdf': return TABLE(['הקוד', 'מה הוא אומר'], [[f'<code class="kc7" {_LTR7}>{_html.escape(c)}</code>', f'**{w}:** {t}'] for c, k, w, t in rows])
    return f'<div class="kful k7 {cls}">' + ''.join(f'<div class="kfr c{k}" data-l="{i + 1}" style="grid-template-columns:minmax(0,1fr) {lw}px"><pre dir="ltr">{_html.escape(c)}</pre>' + ST(n0 + i, HW(w, 22, k) + '<span>' + TX(t) + '</span>', cls='kfe') + '</div>' for i, (c, k, w, t) in enumerate(rows)) + '</div>'


def SPLIT(*cols, gr='1fr 1fr'):
    """Columns with given widths."""
    if MODE == 'pdf': return ''.join(cols)
    return f'<div class="sp7" style="grid-template-columns:{gr}">' + ''.join(f'<div>{c}</div>' for c in cols) + '</div>'


BRK = lambda sid, key, text: SS(sid, 'הפסקה', '<div class="brk brk7">' + TN(key, 600) + f'<p>{TX(text)}</p></div>')
_LAB = 'חוזרים למצגת עם Esc.'
for _p7 in 'abcdef': exec(R(f'content_l7{_p7}.py'))
exec(R('marks7.py'))
exec(R('ltrfix.py'))
