# Meeting 9 (DRAFT, undated). One story: 312 messages a month that nobody reads, and one of them is about an EpiPen. A language model reads and sorts,
# people decide. The model's outputs on these slides were prepared in advance (data_l9.py); every number is computed from them at build time.
LMETA = dict(date='', draft=True, title='בינה מלאכותית בתוך המערכת',
             h1=('312 הודעות,', 'ואחת על אפיפן'),
             sub='הסועדים כותבים, ואף אחד לא מספיק לקרוא. היום מודל שפה נכנס למערכת של הביסטרו: קורא, ממיין, ומעביר לאדם הנכון. ואנחנו קובעים מתי מאמינים לו.',
             cover='איך מודל שפה עובד, איך הופכים טקסט לשורה במסד, איך יודעים שהוא טוב מספיק, כמה זה עולה, מה יוצא מהארגון, ונוהל ביקורת בעמוד אחד.',
             next_h='מנתוני תפעול לנתוני ניתוח',
             next_t='המסד יודע מה קורה הערב. אולאף רוצה לדעת מה קורה ברבעון. במפגש 10 בונים טבלה אחת שממנה יוצאים כל הדוחות.')
LMETA['cover_meta'] = 'כל ההגדרות והדוגמאות, כל שאילתה עם התוצאה שלה, הפעילויות עם התשובות, ומילון המושגים. פלטי המודל הוכנו מראש להדגמה.'
SUMMARY_FIGS = {'b-loop': 'משפט נבנה מילה אחר מילה: בכל צעד המודל בוחר מה סביר עכשיו.', 'c-tpl': 'תבנית קבועה, והודעה אחת בכל פעם.'}
THREAD_L = ['312 הודעות', 'בתוך המודל', 'מטקסט לשורה', 'כמה הוא טוב', 'מחיר ופרטיות', 'לתת לו לעבוד']
exec(R('content_bistro.py'))
exec(R('content_g2.py')); exec(R('content_g4.py')); exec(R('content_g5.py')); exec(R('content_g6.py')); exec(R('content_g8.py')); exec(R('content_g9.py'))
exec(R('weblib.py')); exec(R('envlib.py')); exec(R('data_l9.py'))
W = WEEK()
exec(R('txlib.py'))
PREP = '<div class="prep">' + TX('פלט שהוכן מראש להדגמה. לא רץ כאן מודל.') + '</div>'
_L8 = lambda n, t: [(n, x) for x in t.split('\n')]


def BARS(items, n0=1, cls=''):
    """Bars from the right, one per click. items: (label, percent, colour class)."""
    if MODE == 'pdf':
        return TABLE(['', 'אחוז'], [[a, f'{p}%'] for a, p, c in items])
    return f'<div class="bars8 {cls}">' + ''.join(ST(n0 + i, f'<b>{TX(a)}</b><div class="bt"><i class="{c}" style="width:{p}%"></i></div><em><bdi dir="ltr">{p}%</bdi></em>', cls='br8') for i, (a, p, c) in enumerate(items)) + '</div>'


GL_LESSON = ['llm', 'halluc', 'token', 'ctxwin', 'temp', 'train', 'struct', 'json', 'gold', 'acc', 'recall', 'precis', 'thresh', 'hitl', 'inject', 'localm', 'shadow', 'drift', 'minim', 'audit', 'fallback', 'monitor']
for _f in 'abcdef':
    exec(R(f'content_l9{_f}.py'))
exec(R('ltrfix.py'))
