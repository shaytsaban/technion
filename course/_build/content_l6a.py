# Meeting 6, part 1: all or nothing, taught again slowly. One idea per slide, in this order:
# 1 the problem (every command is saved at once), 2 the idea (a private draft with two buttons, a picture before any SQL word),
# 3 the three words (BEGIN, COMMIT, ROLLBACK), 4 who sees what (four scenarios, tables from a real database with two connections),
# 5 who decides, 6 practice. The numbers in the scenario tables are produced by running the script on a real SQLite file at build time.

opener(1, 'חוב קטן: שלם או כלום', 'לפני הסיפור של היום סוגרים נושא אחד מהמפגש הקודם: איך הזמנה לא נשמרת חצי.',
       ['מה קורה כשכל פקודה נשמרת מיד', 'טיוטה פרטית: לשלוח או למחוק', 'BEGIN, COMMIT ו-ROLLBACK', 'ארבעה מקרים בטבלה אחת'], 10)

# ------------------------------------------------------------------ the real database behind the tables
_IO6 = "INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at) VALUES (1217, 4, 26, 3, '2026-11-27 21:15')"
_II6 = lambda i, d, q, p: f"INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid) VALUES ({i}, 1217, {d}, {q}, {p})"
_CMD = {'begin': 'BEGIN', 'order': _IO6, 'pasta': _II6(30, 1, 1, 62), 'salad0': _II6(31, 2, 0, 44), 'salad': _II6(31, 2, 1, 44), 'fish': _II6(32, 3, 1, 96), 'commit': 'COMMIT', 'rollback': 'ROLLBACK'}
_LBL = {'begin': '`BEGIN`', 'order': 'הזמנה 1217', 'pasta': 'פסטה × 1', 'salad0': 'סלט × 0', 'salad': 'סלט × 1', 'fish': 'דג × 1', 'commit': '`COMMIT`', 'rollback': '`ROLLBACK`', 'crash': 'הטאבלט נכבה', 'skip': 'דג × 1'}
_STT = {'begin': '✔ נפתחה עסקה', 'commit': '✔ נשמר', 'rollback': '✔ בוטל', 'crash': '⚡ החיבור נפסק', 'skip': 'לא נשלחה: הטאבלט נתקע'}
_CNT = {0: 'הזמנה בלי מנות', 1: 'הזמנה ומנה אחת', 2: 'הזמנה ושתי מנות', 3: 'הזמנה ושלוש מנות'}


def _SIM(keys):
    """Runs the script on a real SQLite file. Two connections: the tablet (me) and the kitchen screen (everyone else)."""
    f = os.path.join(_tf.mkdtemp(), 'b.db')
    c = _sq3.connect(f, isolation_level=None); c.executescript(W); c.close()
    me = _sq3.connect(f, isolation_level=None); kit = _sq3.connect(f, isolation_level=None)
    cn = lambda x: (x.execute('SELECT COUNT(*) FROM orders WHERE order_id = 1217').fetchone()[0], x.execute('SELECT COUNT(*) FROM order_items WHERE order_id = 1217').fetchone()[0])
    out, last = [], (0, 0)
    for k in keys:
        if k == 'crash':
            me.close(); me = None; out.append(dict(k=k, ok=True, me=None, kit=cn(kit)))
        elif k == 'skip':
            out.append(dict(k=k, ok=True, me=cn(me), kit=cn(kit)))
        else:
            try:
                me.execute(_CMD[k]); ok = True
            except _sq3.Error as e:
                assert 'quantity >= 1' in str(e), e; ok = False
            out.append(dict(k=k, ok=ok, me=cn(me), kit=cn(kit)))
    kit.close()
    if me: me.close()
    return out


def _cnt(c):
    return 'לא רלוונטי' if c is None else ('כלום' if c == (0, 0) else _CNT[c[1]])


def TV(head, rows, n0=1):
    """A table whose rows appear one per click. A cell that starts with g| r| y| is tinted green, red or yellow."""
    h = ''.join(f'<th>{TX(x)}</th>' for x in head)
    def cell(c):
        m = re.match(r'^([gry])\|(.*)$', c, re.S)
        return f'<td class="{m.group(1)}">{TX(m.group(2))}</td>' if m else f'<td>{TX(c)}</td>'
    b = ''.join(f'<tr class="st" data-n="{(n0 + i) * 10}">' + ''.join(cell(c) for c in r) + '</tr>' for i, r in enumerate(rows))
    return f'<table class="tbl2 tv"><tr>{h}</tr>{b}</table>'


def _rows(script, draft):
    sim = _SIM(script)
    rows = []
    for key, r in zip(script, sim):
        stt = _STT.get(key, '✔ עברה' if r['ok'] else 'r|✘ נעצרה: הכמות חייבת להיות 1 לפחות')
        kit = r['kit']
        rows.append([_LBL[key], stt, ('r|' if kit != (0, 0) else '') + _cnt(kit)])
    return rows, sim


def _LEG(draft):
    return '<div class="tvleg"><span class="r">המטבח רואה חצי הזמנה</span></div>'


_rows0, _sim0 = _rows(['order', 'pasta', 'salad0', 'skip'], False)
assert _sim0[-1]['kit'] == (1, 1)
SS('t-q1', 'בלי עסקה: מה המטבח רואה אחרי כל פקודה',
   P('אותו סיפור, שורה אחר שורה. מסתכלים על העמודה האחרונה: מה מופיע על מסך המטבח.') + TV(['הפקודה', 'מה קרה', 'מה המטבח רואה'], _rows0) + _LEG(False) +
   ST(5, TX('**בלי עסקה, כל פקודה נשמרת ברגע שהיא עוברת.** לזה קוראים [[autocommit|שמירה אוטומטית]]. פקודה שנשמרה אי אפשר למשוך, ולכן המטבח מקבל חצי הזמנה.'), cls='band dg'),
   kick='הבעיה')

# ------------------------------------------------------------------ 2. the idea, as a picture, before any SQL word
_Y6 = [60, 118, 176, 234]
_DX, _KX = 515, 95
_FR = [(20, 12, 300, 336, '', 0, 'kframe'), (440, 12, 300, 336, '', 0, 'kframe'),
       (20, 18, 300, 34, '🍳 המטבח: מה שכולם רואים', 0, 'kcap'), (440, 18, 300, 34, '📱 הטיוטה של דנה: רק היא רואה', 0, 'kcap')]
KIN('t-draft', 'הרעיון: טיוטה פרטית, ושני כפתורים', 'הרעיון: טיוטה פרטית',
    'דנה כותבת את ההזמנה בטאבלט. הפעם היא לא שולחת כל שורה למטבח מיד: היא כותבת טיוטה, ושולחת אותה רק כשהכול מוכן.',
    ['דנה פותחת טיוטה חדשה. **הטיוטה ריקה, והמטבח ריק.**', 'ההזמנה והפסטה נכנסות **לטיוטה.** המטבח עדיין לא רואה כלום.', 'גם הסלט והדג נכנסים לטיוטה, והכול תקין. **המטבח עדיין ריק.**',
     'דנה לוחצת ״שלח למטבח״. **כל הטיוטה עוברת למטבח, יחד.**', 'עכשיו המטבח רואה הזמנה שלמה. **אף פעם לא חלק ממנה.**'],
    [('הזמנה 1217', [None, None, (_DX, _Y6[0], 'kp1'), (_DX, _Y6[0], 'kp1'), (_KX, _Y6[0], 'kp1 kok')], 'kt'),
     ('פסטה × 1', [None, None, (_DX, _Y6[1], 'kp1'), (_DX, _Y6[1], 'kp1'), (_KX, _Y6[1], 'kp1 kok')], 'kt'),
     ('סלט × 1', [None, None, None, (_DX, _Y6[2], 'kp1'), (_KX, _Y6[2], 'kp1 kok')], 'kt'),
     ('דג × 1', [None, None, None, (_DX, _Y6[3], 'kp1'), (_KX, _Y6[3], 'kp1 kok')], 'kt')],
    'טיוטה היא מקום פרטי: **רק מי שכתב אותה רואה אותה.** כולם אחרים, כאן המטבח, רואים רק מה שנשלח.', hh=360,
    marks=_FR + [(440, 296, 300, 44, '<span class="ksay">טיוטה פתוחה</span>', 1, '', 4), (20, 296, 300, 44, '<span class="ksay">המטבח: ריק</span>', 1, '', 4),
                 (20, 296, 300, 44, '<span class="ksay green">✔ במטבח: הזמנה שלמה</span>', 5, '')],
    pdf=TABLE(['שלב', 'הטיוטה של דנה', 'המטבח'], [['פותחים טיוטה', 'ריקה', 'ריק'], ['אחרי ההזמנה והפסטה', 'הזמנה ומנה אחת', 'ריק'], ['אחרי הסלט והדג', 'הזמנה ושלוש מנות', 'ריק'], ['אחרי ״שלח למטבח״', 'ריקה', 'הזמנה ושלוש מנות']]),
    kick='תמונה, בלי שום פקודה')

SS('t-names', 'עכשיו נותנים שמות: BEGIN, COMMIT, ROLLBACK',
   ROW(DEF('[[tx|עסקה]] (Transaction)', 'הזמן שבין פתיחת הטיוטה לבין שליחה או מחיקה שלה: כל הפקודות שבו נשמרות יחד, או לא נשמרות בכלל.', 'הזמנה 1217 ושלוש המנות שלה, מ-`BEGIN` ועד `COMMIT`.', 1),
       PIC('✉️', 'כמו טיוטה של הודעה', 'כותבים, ורק כשלוחצים ״שלח״ ההודעה יוצאת. מוחקים את הטיוטה, ואף אחד לא ראה אותה.', 2)) +
   '<div class="tx3">' + ''.join(ST(3 + i, f'<code dir="ltr">{a}</code><b>{TX(b)}</b><small>{TX(c)}</small>', cls='txc ' + k) for i, (a, b, c, k) in enumerate([
       ('BEGIN', 'פותחים טיוטה', 'מעכשיו כל פקודה נכנסת לטיוטה. רק מי שכתב אותה רואה אותה.', 't1'),
       ('COMMIT', 'שולחים את הטיוטה', 'כל מה שבטיוטה נשמר במסד, יחד, וכולם רואים אותו.', 't2'),
       ('ROLLBACK', 'מוחקים את הטיוטה', 'כל מה שבטיוטה נמחק. המסד נשאר בדיוק כמו לפני BEGIN.', 't3')])) + '</div>' +
   BAND('tip', 'כל עסקה נגמרת באחד משניים: [[commit|COMMIT]] או [[rollback|ROLLBACK]]. את הפתיחה עושה [[begin|BEGIN]].', 6), kick='שלוש מילים')

# ------------------------------------------------------------------ 4. four cases, one table (every result from the real database)
def _END(script):
    return _SIM(script)[-1]['kit']


_C4 = [(['begin', 'order', 'pasta', 'salad', 'fish', 'commit'], 'כל הפקודות עברו', '`COMMIT`', (1, 3)),
       (['begin', 'order', 'pasta', 'salad0', 'rollback'], 'הסלט נעצר', '`ROLLBACK`', (0, 0)),
       (['begin', 'order', 'pasta', 'salad0', 'commit'], 'הסלט נעצר', '`COMMIT`, בטעות', (1, 1)),
       (['begin', 'order', 'pasta', 'crash'], 'הטאבלט נכבה באמצע', 'שום דבר', (0, 0))]
for k, _, _, want in _C4: assert _END(k) == want, (k, _END(k))
SS('t-four', 'ארבעה מקרים, טבלה אחת',
   TV(['מה קרה בדרך', 'מה נשלח בסוף', 'מה המטבח רואה'],
      [[w, c, ('g|' if e == (1, 3) else ('r|' if e != (0, 0) else '')) + _cnt(e)] for k, w, c, e in _C4]) +
   ST(5, TX('**הכלל:** הכול עבר, שולחים `COMMIT`. משהו נעצר, שולחים `ROLLBACK`. המסד לא מחליט לבד: **התוכנית מחליטה.** ועסקה שלא נסגרה, המסד מבטל.'), cls='band dg'),
   kick='מי רואה מה בסוף')

DRAG('t-p3', 'מה שולחים אחרי כישלון?', 'פעילות: איך מסיימים את העסקה אחרי כישלון?',
     'השלימו את הפקודה האחרונה, כך שחצי הזמנה לא תגיע למטבח.',
     ['BEGIN;', 'INSERT INTO orders ...;', 'INSERT INTO order_items ...;  -- pasta: OK', 'INSERT INTO order_items ...;  -- salad: ERROR', '⟦a⟧;'],
     [('ROLLBACK', 'הסלט נכשל. מה עושים עם הטיוטה?', 'מוחקים אותה: ROLLBACK. אם נשלח COMMIT, ההזמנה והפסטה יישמרו כחצי הזמנה.', 'מוחקים את הטיוטה.')],
     extra=['COMMIT', 'SELECT', 'BEGIN'], setup=None,
     story='הטאבלט של דנה שלח ארבע פקודות. הסלט נכשל, והפקודה האחרונה עוד לא נשלחה.',
     pre='<div class="dpq"><b>🤔 לפני שגוררים:</b> ' + TX('מה המטבח יראה אם נשלח COMMIT? ומה אם נשלח ROLLBACK?') + '</div><div class="dpt"><small>מה קרה עד עכשיו</small>' + MINI(['הפקודה', 'התוצאה'], [['BEGIN', '✔'], ['הזמנה', '✔'], ['פסטה', '✔'], ['סלט × 0', '✘']], marks={(3, 1): 'r'}) + '</div>',
     result=_OK('הטיוטה נמחקה, והמטבח ריק. **אם היינו שולחים COMMIT, המטבח היה מקבל הזמנה עם מנה אחת מתוך שלוש.**'), kick='גוררים')

