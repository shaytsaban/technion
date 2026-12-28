# Meeting 6, part 1: COMMIT and ROLLBACK, rebuilt 28.12.2026 after Shay's note ("still not clear: when is BEGIN sent, does COMMIT move everything at once, is ROLLBACK together with COMMIT or on its own").
# One picture carries the part: the full code, line by line, and beside every line what it means, what is in the draft, and what the kitchen sees. The pencil colours each part.
# Order: the last exercise of meeting 5 -> three questions -> an everyday case -> the full code -> the code with COMMIT -> answers 1 and 2 -> practice -> the same code with ROLLBACK -> answer 3 -> practice.
exec(R('txlib.py'))

opener(1, 'הכול או כלום', 'כך עובדים COMMIT ו-ROLLBACK. מחפשים את הדג בקוד קצר, ובכל שורה שואלים: מה המטבח רואה עכשיו?',
       ['למה צריך את זה: כסף שנעלם באמצע', 'הקוד המלא, והחלקים שלו', 'חלון המטבח: מי רואה מה, ומתי', 'איך המערכת יודעת לבחור ב-ROLLBACK', 'תרגול קצר אחרי כל שלב'], 65,
       note='**ממשיכים מהתרגיל האחרון של מפגש 5:** איסוף הספה בעסקה אחת. שם סידרנו את הפקודות. היום מבינים מה כל אחת עושה.')

_NM = {1: 'פסטה', 2: 'סלט', 3: 'דג'}


def _SNAP(keys):
    """After every command: the rows of order 1217 as the tablet sees them, and as the kitchen (another connection) sees them."""
    f = os.path.join(_tf.mkdtemp(), 's.db')
    c = _sq3.connect(f, isolation_level=None); c.executescript(W); c.close()
    me = _sq3.connect(f, isolation_level=None); kit = _sq3.connect(f, isolation_level=None)

    def see(x):
        o = x.execute('SELECT COUNT(*) FROM orders WHERE order_id = 1217').fetchone()[0]
        it = x.execute('SELECT dish_id, quantity FROM order_items WHERE order_id = 1217 ORDER BY item_id').fetchall()
        return (['הזמנה 1217, שולחן 4'] if o else []) + [f'{_NM[d]} × {q}' for d, q in it]
    out = []
    for k in keys:
        try:
            me.execute(_CMD[k]); ok = True
        except _sq3.Error as e:
            assert 'quantity >= 1' in str(e), e; ok = False
        out.append(dict(ok=ok, me=see(me), kit=see(kit)))
    me.close(); kit.close()
    return out


def _SCR(title, rows, cls, empty='המסך ריק'):
    body = ''.join(f'<li>{TX(r)}</li>' for r in rows) or f'<li class="no">{empty}</li>'
    return f'<div class="scr {cls}"><h5>{title}</h5><ul>{body}</ul></div>'



# ------------------------------------------------------------------ the one picture of this part
_IS = "INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at)\nVALUES (1217, 4, 26, 3, '2026-11-27 21:15');"
_IT = lambda i, d, q, p: f'INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid)\nVALUES ({i}, 1217, {d}, {q}, {p});'
_SHORT = {'begin': 'BEGIN;', 'order': 'INSERT INTO orders ...;', 'pasta': 'INSERT ... (pasta, 1);', 'salad': 'INSERT ... (salad, 1);', 'salad0': 'INSERT ... (salad, 0);', 'commit': 'COMMIT;', 'rollback': 'ROLLBACK;'}
_KIND = {'begin': 'b', 'commit': 'c', 'rollback': 'x'}
_TK = {'הזמנה 1217, שולחן 4': '🧾 הזמנה 1217'}


def _tk(rows, cls, empty):
    return f'<div class="tks {cls}">' + (''.join(f'<span>{TX(_TK.get(r, r))}</span>' for r in rows) or f'<em>{empty}</em>') + '</div>'


def CMAP(sid, h, keys, kick, rule, intro):
    """The code in one table: after every line, what is in the draft and what the kitchen sees. One click a line."""
    sn = _SNAP(keys); end = lambda k: k in ('commit', 'rollback')
    if MODE == 'pdf':
        S(sid, h, h, TABLE(['נשלחה השורה', 'בטיוטה', 'המטבח רואה'], [[f'`{_SHORT[k]}`', 'נסגרה' if end(k) else ', '.join(t['me']) or 'ריקה', ', '.join(['1216'] + t['kit'])] for k, t in zip(keys, sn)]) + BAND('dg', rule)); return sn
    out = '<div class="cmh"><b>נשלחה השורה</b><b>📝 על המגש: הטיוטה</b><b>🍳 מה המטבח רואה</b></div>'
    for i, (k, t) in enumerate(zip(keys, sn)):
        dr = _tk(t['me'], 'dr', 'ריקה') if not end(k) else _tk([], 'dr', 'נסגרה' if k == 'commit' else 'נזרקה')
        out += f'<div class="cmr {_KIND.get(k, "w")}" data-l="{i + 1}"><code dir="ltr">{_html.escape(_SHORT[k])}</code>' + ST(i + 1, dr, cls='cmd1') + ST(i + 1, _tk(['🧾 1216'] + t['kit'], 'ktc', ''), cls='ckit') + '</div>'
    S(sid, h, h, P(intro) + f'<div class="cmap">{out}</div>' + ST(len(keys) + 1, TX(rule), cls='band dg'), kick=KICK(kick))
    return sn


BIN = '<span class="bn0">🗑️</span>'
def WHO(k):
    """The same waitress (with her name tag) and the same cook as in the cartoons, still."""
    if k == 'dana': b = _TNS['_torso'](66, 118, 84, 60, '#2f8f86', True) + _TNS['_head'](66, 70, .92, 'dana', 'open', 'up', 'smile', True) + _TNS['_tag'](66, 153, 1.36)
    else: b = _TNS['_torso'](66, 134, 84, 44, '#ffffff') + _TNS['_head'](66, 98, .8, 'cook', 'open', 'up', 'smile')
    return f'<svg viewBox="0 0 132 176" width="118" height="157" dir="ltr" aria-hidden="true">{b}</svg>'
_CH = {'order': ('🧾', 'הזמנה 1217'), 'pasta': ('🍝', 'פסטה × 1'), 'salad': ('🥗', 'סלט × 1'), 'salad0': ('🥗', 'סלט × 0')}


def SHUT(sid, h, keys, says, cook, kick, pen=True):
    """The kitchen window: BEGIN lowers the shutter, every INSERT puts a thing on Dana's tray behind it, COMMIT lifts it and the whole tray goes through, ROLLBACK empties the tray.
    Without BEGIN the shutter stays up, and every thing goes through alone. What the kitchen has at the end is checked against a real database."""
    sn = _SNAP(keys); n = len(keys); begun = keys[0] == 'begin'; last = keys[-1]
    if MODE == 'pdf':
        S(sid, h, h, TABLE(['הפקודה', 'מה קורה', 'הטבח אומר'], [[f'`{_SHORT[k]}`', says[i], f'״{cook[i + 1]}״'] for i, k in enumerate(keys)])); return sn
    code = ''.join(f'<code class="{_KIND.get(k, "w")}{" bad" if k == "salad0" else ""}" data-l="{i + 1}">{_html.escape(_SHORT[k])}</code>' for i, k in enumerate(keys))
    mk = ''.join(f'<i class="st m{ {"begin": "B", "commit": "C", "rollback": "R"}[k]}" data-n="{(i + 1) * 10}"></i>' for i, k in enumerate(keys) if k in ('begin', 'commit', 'rollback'))
    chips = ''.join(ST(i + 1, f'<em>{_CH[k][0]}</em>{TX(_CH[k][1])}', cls='chp' + (' bad' if k == 'salad0' else '')) for i, k in enumerate(keys) if k in _CH)
    talk = f'<p class="t0"><span>{TX(cook[0])}</span></p>' + ''.join(ST(i + 1, f'<span>{TX(cook[i + 1])}</span>', tag='p') for i in range(n))
    S(sid, h, h, f'<div class="shut {"clo" if begun else "opn"}">{mk}<div class="shc"><h5>הקוד</h5><div dir="ltr">{code}</div></div>'
      f'<div class="shs"><div class="dna"><h5>{"המגש של לידיה = הטיוטה" if begun else "הצד של לידיה: אין טיוטה"}</h5><span class="who">{WHO("dana")}</span></div>'
      f'<div class="win"><div class="shx"><b>סגור</b></div></div>'
      f'<div class="kch"><h5>המטבח</h5><span class="tk0">🧾 1216</span><span class="who">{WHO("cook")}</span><div class="tlk">{talk}</div></div><div class="try1">{chips if begun else ""}</div><div class="try2">{chips if not begun else ""}</div>{BIN if last == "rollback" else ""}</div></div>'
      '<div class="says">' + ''.join(ST(i + 1, f'<p>{TX(t)}</p>') for i, t in enumerate(says)) + '</div>', kick=KICK(kick))
    for i, k in enumerate(keys):
        PEN(sid, i + 1, ('ring', f'.shc code[data-l="{i + 1}"]', 'r') if k == 'salad0' else ('hl', f'.shc code[data-l="{i + 1}"]', {'begin': '#9cc4ff', 'commit': '#8fe3b4', 'rollback': '#ffb3a6'}.get(k, '#ffd84d')))
    return sn


# ------------------------------------------------------------------ 0. where meeting 5 stopped, and the three questions
SS('t-prev', 'כאן עצרנו: איסוף הספה, בעסקה אחת',
   P('זה הסדר שבניתם בסוף מפגש 5. **שלוש השורות באמצע ברורות: רושמים. מה עושות הראשונה והאחרונה?**') +
   (UL(['BEGIN', 'רושמים את האיסוף', 'רושמים את הספה', 'מעדכנים את הפנייה', 'COMMIT']) if MODE == 'pdf' else
    '<div class="prv">' + ''.join(f'<div class="{k}"><i>{i + 1}</i><b>{TX(a)}</b></div>' for i, (a, k) in enumerate([('`BEGIN`', 'e'), ('רושמים את האיסוף, עם המשאית והשעה', ''), ('רושמים את הספה, עם מספר האיסוף', ''), ('מעדכנים את הפנייה של התורם ל״נאספה״', ''), ('`COMMIT`', 'e')])) + '</div>'), kick='ממשיכים ממפגש 5')
PEN('t-prev', 1, ('ring', '"BEGIN"', 'b'), ('note', '"BEGIN"', 'left', 'מה זה פותח?', 24, 'b'))
PEN('t-prev', 2, ('ring', '"COMMIT"', 'g'), ('note', '"COMMIT"', 'left', 'מה זה סוגר?', 24, 'g'))

_Q3 = [('BEGIN', 'שולחים אותו כשרוצים להתחיל הזמנה שלמה, **לפני** שמשהו מגיע למטבח? או דווקא כשרוצים שהמטבח יראה שלב אחר שלב?', 'b'),
       ('COMMIT', 'שולחים אותו כשההזמנה גמורה, ואז הכול עובר **במכה אחת?**', 'g'),
       ('ROLLBACK', 'הוא בא **ביחד** עם COMMIT, או שהוא פקודה נפרדת? ולמה?', 'r')]
SS('t-q3', 'שלוש שאלות שכולם שואלים',
   (UL([f'{a}: {b}' for a, b, c in _Q3]) if MODE == 'pdf' else
    '<div class="qq3">' + ''.join(ST(i + 1, f'<b class="{c}" dir="ltr">{a}</b><p>{TX(b)}</p><div class="qqa">' + HW('?', 46, c) + '</div>', cls='qq') for i, (a, b, c) in enumerate(_Q3)) + '</div>') +
   BAND('tip', 'נענה על כל אחת בעזרת הקוד, ונחזור לשקף הזה בסוף החלק עם שלוש תשובות.', 4), kick='מה לא ברור')

# ------------------------------------------------------------------ A. why, without a computer
_BAL = lambda r, a, m=None: MINI(['חשבון', 'יתרה (ש״ח)'], [['רינה', r], ['עמית', a]], marks=m or {}, cls='xl')
SS('t-bank1', 'רינה מעבירה לעמית 500 ש״ח',
   P('העברה אחת בעיניים שלנו. **במסד הנתונים אלה שתי פעולות נפרדות.**') +
   ROW(CARD('<b class="ct">1️⃣ להוריד</b>' + P('500 ש״ח מהחשבון של רינה'), 2), CARD('<b class="ct">2️⃣ להוסיף</b>' + P('500 ש״ח לחשבון של עמית'), 3)) +
   ST(1, '<small class="ttl">לפני ההעברה</small>' + _BAL('1,000', '200'), cls='mid'), kick='מתחילים בלי SQL')

SS('t-bank2', 'אחרי הפעולה הראשונה בלבד',
   P('ההורדה בוצעה. ההוספה עוד לא. **שאלה לכיתה: כמה כסף יש עכשיו לשניהם יחד?**') +
   ROW('<div>' + '<small class="ttl">לפני: 1,200 ביחד</small>' + _BAL('1,000', '200') + '</div>',
       ST(1, '<small class="ttl">באמצע: 700 ביחד</small>' + _BAL('500', '200', {(0, 1): 'r'}))) +
   BAND('dg', '**500 ש״ח לא נמצאים בשום חשבון.** לרגע אחד זה בסדר, אם הפעולה השנייה תגיע.', 2), kick='הרגע המסוכן')

PREDICT('t-bank3', 'והחשמל נופל בדיוק עכשיו', 'אחרי ההורדה מרינה, לפני ההוספה לעמית, המחשב נכבה. אם כל פעולה נשמרת לבד, מה נשאר במסד?',
        ['לרינה 500, לעמית 200', 'לרינה 1,000, לעמית 200', 'לרינה 500, לעמית 700'], 0,
        'ההורדה כבר נשמרה. ההוספה לא קרתה. **500 ש״ח נעלמו,** ואף אחד לא קיבל הודעה. רינה תתקשר לבנק, ועמית יגיד שלא קיבל.')

SS('t-bank4', 'מה היינו רוצים שיקרה?',
   TV(['מה קרה', 'רינה', 'עמית', 'מקובל?'], [['שתי הפעולות הצליחו', '500', '700', 'g|✔ הכסף עבר'],
                                             ['אף פעולה לא נשמרה', '1,000', '200', 'g|✔ אפשר לנסות שוב'],
                                             ['רק אחת נשמרה', '500', '200', 'r|✘ כסף נעלם']]) +
   ST(4, TX('**יש רק שני מצבים מותרים: הכול, או כלום.** מה שאסור הוא האמצע. על זה בדיוק אחראיות שלוש הפקודות של היום.'), cls='band dg'), kick='הדרישה')

SS('t-order4', 'בביסטרו: הזמנה אחת, ארבע כתיבות',
   P('הזמנה 1217 נראית כמו דבר אחד. **במסד היא ארבע שורות, ארבע פקודות:**') +
   TV(['פקודה', 'לאיזו טבלה', 'מה נכתב'], [['1', '`orders`', 'שולחן 4, מלצרית לידיה'], ['2', '`order_items`', 'פסטה × 1'], ['3', '`order_items`', 'סלט × 1'], ['4', '`order_items`', 'דג × 1']]) +
   ST(5, TX('בין פקודה לפקודה יש רגע. **ברגע הזה יכול לקרות משהו:** רשת נופלת, טאבלט נכבה, כלל במסד עוצר שורה.'), cls='band trap'), kick='אותה בעיה, אצלנו')

_rows0, _sim0 = _rows(['order', 'pasta', 'salad0', 'skip'], False)
assert _sim0[-1]['kit'] == (1, 1)
SS('t-q1', 'ומה קורה היום, אם לא עושים כלום',
   P('הפעם לידיה טעתה, וכתבה בסלט כמות 0. **עקבו אחרי הדג, ואחרי העמודה האחרונה.**') + TV(['הפקודה', 'מה קרה', 'מה המטבח רואה'], _rows0) + _LEG(False) +
   ST(5, TX('**אם לא מבקשים אחרת, כל פקודה נשמרת ברגע שהיא עוברת.** לזה קוראים [[autocommit|שמירה אוטומטית]]. פקודה שנשמרה אי אפשר לבטל.'), cls='band dg'),
   kick='הבעיה')

SS('t-cost', 'כמה עולה חצי הזמנה?',
   '<div class="tx3">' + ''.join(ST(1 + i, f'<code>{a}</code><b>{TX(b)}</b><small>{TX(c)}</small>', cls='txc ' + k) for i, (a, b, c, k) in enumerate([
       ('🍳', 'המטבח', 'מכין פסטה אחת, ולא יודע שחסרות שתי מנות.', 't3'),
       ('🧾', 'הקופה', 'החשבון יוצא חסר, או שהמלצרית משחזרת אותו מהזיכרון.', 't3'),
       ('🙍', 'השולחן', 'שניים מחכים, אחד אוכל. הם כבר לא יחזרו לביסטרו.', 't3')])) + '</div>' +
   BAND('dg', '**זו לא תקלה טכנית. זו טעות עסקית, שהמערכת ייצרה.** המסד עשה בדיוק מה שביקשו ממנו.', 4), kick='למה למנהל אכפת')

SS('t-life', 'את הרעיון אתם כבר מכירים',
   TV(['איפה', 'עובדים בטיוטה', '״בצעו״', '״בטלו״'], [['✉️ דוא״ל', 'כותבים הודעה', 'שלח', 'מחק טיוטה'], ['🛒 קנייה באתר', 'מוסיפים לסל', 'אשר הזמנה', 'רוקן סל'],
                                                     ['📝 מסמך', 'עורכים', 'שמור', 'סגור בלי לשמור']]) +
   ST(4, TX('בשלושתם: עד שלוחצים ״בצעו״, **אף אחד אחר לא רואה,** ואפשר לוותר על הכול. במסד הנתונים זה אותו דבר.'), cls='band tip'), kick='מהחיים')


PEN('t-bank1', 1, ('und', '"שתי פעולות נפרדות."', 'r'))
PEN('t-bank2', 1, ('ring', 't2r1c2', 'r'), ('note', 't2r1c2', 'left', '- 500', 26, 'r'))
PEN('t-bank2', 2, ('note', 't2r2c2', 'left', 'עוד לא הגיע', 24, 'r'))
PEN('t-bank4', 3, ('ring', 'r3c4', 'r'))
PEN('t-bank4', 4, ('ring', '"הכול, או כלום."', 'r'))
PEN('t-order4', 4, ('hl', '"ארבע שורות, ארבע פקודות"'))
PEN('t-q1', 4, ('ring', 'r4c3', 'r'), ('at', 1222, 527, 'הנה הדג: הוא לא נשלח בכלל!', 30, 'b'))
PEN('t-q1', 5, ('und', '"כל פקודה נשמרת ברגע שהיא עוברת."', 'r'))
SIDE('t-cost', 'third', 4, 330)
PEN('t-life', 4, ('hl', '"אף אחד אחר לא רואה,"'), ('ring', 't1r1c3', 'g'), ('ring', 't1r1c4', 'r'))
# ------------------------------------------------------------------ B. the full code, part by part
_FULL = [('begin', 'BEGIN;', 'טיוטה חדשה', 'b'), ('order', _IS, 'שולחן 4, לידיה (26)', 'w'),
         ('pasta', _IT(30, 1, 1, 62), 'פסטה, 62 ש״ח', 'w'), ('salad', _IT(31, 2, 1, 44), 'סלט, 44 ש״ח', 'w'),
         ('commit', 'COMMIT;', 'שומרים הכול יחד', 'c')]
assert _SNAP([k for k, *_ in _FULL])[-1]['kit'] == ['הזמנה 1217, שולחן 4', 'פסטה × 1', 'סלט × 1']
SS('k-full', 'הקוד המלא: חמש פקודות, שלושה חלקים',
   (TABLE(['הקוד', 'מה הוא עושה'], [[f'`{_html.escape(c)}`', t] for k, c, t, z in _FULL]) if MODE == 'pdf' else
    '<div class="kful">' + ''.join(f'<div class="kfr {z}" data-l="{i + 1}"><pre dir="ltr">{_html.escape(c)}</pre>' + ST(i + 1, HW({'b': 'פתיחה', 'w': 'כתיבה', 'c': 'סיום'}[z], 20, {'b': 'b', 'w': 'o', 'c': 'g'}[z]) + '<span>' + TX(t) + '</span>', cls='kfe') + '</div>' for i, (k, c, t, z) in enumerate(_FULL)) + '</div>') +
   BAND('dg', '**מ-`BEGIN` ועד `COMMIT` זו [[tx|עסקה]] אחת** (Transaction). הורדנו את הדג, כדי שהקוד ייכנס למסך. **מכאן 1217 היא פסטה אחת וסלט אחד.**', 6), kick='הקוד כולו, על מסך אחד')
PEN('k-full', 1, ('hl', '"BEGIN;"', '#9cc4ff'))
PEN('k-full', 2, ('hl', '"(1217, 4, 26, 3, \'2026-11-27 21:15\')"'))
PEN('k-full', 3, ('hl', '"(30, 1217, 1, 1, 62)"'))
PEN('k-full', 4, ('hl', '"(31, 1217, 2, 1, 44)"'))
PEN('k-full', 5, ('hl', '"COMMIT;"', '#8fe3b4'))
PEN('k-full', 6, ('und', '"1217"#1', 'r'), ('und', '"1217"#2', 'r'), ('und', '"1217"#3', 'r'))

_COLS = [('item_id', '31', 'מספר השורה'), ('order_id', '1217', 'לאיזו הזמנה'), ('dish_id', '2', 'איזו מנה: סלט'), ('quantity', '1', 'כמה יחידות'), ('price_paid', '44', 'המחיר, בש״ח')]
SS('k-ins', 'איך קוראים שורת כתיבה אחת',
   P('`INSERT INTO` אומר לאיזו טבלה. בסוגריים הראשונים שמות העמודות, ובשניים הערכים, **באותו סדר.** נקודה-פסיק אומרת: סוף הפקודה.') +
   (TABLE(['העמודה', 'הערך', 'מה זה'], [[f'`{a}`', b, c] for a, b, c in _COLS]) if MODE == 'pdf' else
    '<div class="kins" dir="ltr"><div class="l"><span>INSERT INTO</span> <b>order_items</b></div><div class="c">' + ''.join(f'<code class="a{i}">{a}</code>' for i, (a, b, c) in enumerate(_COLS)) + '</div><div class="c v"><span class="vl">VALUES</span>' +
    ''.join(f'<code class="v{i}">{b}</code>' for i, (a, b, c) in enumerate(_COLS)) + '<i>;</i></div><div class="c m" dir="ltr">' + ''.join(ST(i // 2 + 1, f'<bdi dir="rtl">{TX(c)}</bdi>') for i, (a, b, c) in enumerate(_COLS)) + '</div></div>'), kick='תזכורת קצרה')
PEN('k-ins', 1, ('arr', '.a0', '.v0', 'b', 0), ('arr', '.a1', '.v1', 'b', 0))
PEN('k-ins', 2, ('arr', '.a2', '.v2', 'r', 0), ('arr', '.a3', '.v3', 'r', 0))
PEN('k-ins', 3, ('arr', '.a4', '.v4', 'g', 0), ('ring', '.kins .v i', 'r'))

SS('k-who', 'ומי לוחץ על BEGIN? אף אחד',
   (TABLE(['מי', 'מה קורה'], [['לידיה', 'בוחרת מנות. זו רק רשימה על המסך'], ['לידיה', 'לוחצת פעם אחת: ״שלח למטבח״'], ['התוכנית', 'שולחת למסד את חמש השורות, מ-BEGIN ועד COMMIT, ברצף'], ['המטבח', 'רואה הזמנה שלמה']]) if MODE == 'pdf' else
    '<div class="kwho">' + ''.join(ST(i + 1, c, cls='kw ' + z) for i, (c, z) in enumerate([
      ('<b>לידיה בוחרת מנות</b><div class="ktab"><span>פסטה × 1</span><span>סלט × 1</span><em>🍽️ שלח למטבח</em></div><small>זו רק רשימה על המסך</small>', ''),
      ('<b>לחיצה אחת</b><span class="kbig">👆</span><small>על ״שלח למטבח״</small>', ''),
      ('<b>התוכנית שולחת למסד</b><pre dir="ltr">BEGIN;\nINSERT ...;\nINSERT ...;\nINSERT ...;\nCOMMIT;</pre><small>הקוד שרון כתב מראש. רץ בשבריר שנייה</small>', 'code'),
      ('<b>המטבח רואה</b><div class="ktab g"><span>🧾 1217</span><span>פסטה × 1</span><span>סלט × 1</span></div><small>הזמנה שלמה</small>', '')])) + '</div>') +
   BAND('tip', '**הכפתור אינו COMMIT.** הרשימה שעל המסך עוד לא במסד. הלחיצה מפעילה את התוכנית, והתוכנית שולחת את חמש השורות. **בשקפים הבאים היא עובדת בהילוך איטי: שורה בכל קליק.**', 5), kick='מי עושה מה')
PEN('k-who', 2, ('ring', '.ktab em', 'r'), ('arr', '.kw:nth-child(2) .kbig', '.ktab em', 'r', .25))
PEN('k-who', 3, ('brace', '.kw.code pre', '.kw.code pre', 'l', 'b'))
PEN('k-who', 4, ('tick', '.kw:nth-child(4) small'))

# ------------------------------------------------------------------ B2. the kitchen window: three stories with one picture
SS('k-win', 'חלון ההגשה, והתריס שלו',
   P('מה שעובר בחלון, הטבח רואה ומתחיל לבשל. **לכל הזמנה חלון משלה, ותריס משלה.** הזמנות אחרות ממשיכות להגיע אליו כרגיל.') +
   (TABLE(['הפקודה', 'התריס', 'מה זה אומר'], [['BEGIN', 'יורד', 'לידיה מכינה מגש, והמטבח לא רואה'], ['COMMIT', 'עולה, והמגש עובר', 'המטבח רואה הכול יחד'], ['ROLLBACK', 'המגש מתרוקן, ואז התריס עולה', 'המטבח לא יודע שהיה משהו']]) if MODE == 'pdf' else
    '<div class="wn3">' + ''.join(ST(i + 1, f'<div class="wn {z}"><i></i>{e}</div>' + HW(t, 26, z) + f'<b dir="ltr" class="{z}">{a}</b><p>{TX(c)}</p>', cls='wnc') for i, (a, t, c, z, e) in enumerate([
      ('BEGIN', 'התריס יורד', 'המגש מוכן בצד. המטבח לא רואה אותו.', 'b', ''), ('COMMIT', 'התריס עולה', 'כל המגש עובר. המטבח רואה הכול.', 'g', '<em>🧾🍝🥗</em>'), ('ROLLBACK', 'המגש מתרוקן', 'מאחורי תריס סגור. המטבח לא יודע שהיה משהו.', 'r', '<em class="bnx">🗑️</em>')])) + '</div>'), kick='תמונה אחת לכל החלק')

_o = SHUT('s-open', 'סיפור ראשון: בלי BEGIN, החלון פתוח', ['order', 'pasta', 'salad'],
     ['ההזמנה עוברת בחלון **מיד.** עוד אין בה מנות.', 'הפסטה עוברת לבד. **הטבח כבר מבשל חצי הזמנה.** תקלה עכשיו? זה מה שיישאר אצלו.', 'הסלט הגיע. הפעם זה הסתיים בטוב, **אבל המטבח ראה שלב אחר שלב.**'],
     ['אצלי רק 1216', 'הזמנה 1217, ריקה?', 'רק פסטה? טוב, מתחיל', 'אה, גם סלט!'], 'בלי עסקה')
assert [len(t['kit']) for t in _o] == [1, 2, 3]

_c = SHUT('s-ok', 'סיפור שני: עם BEGIN, ובסוף COMMIT', ['begin', 'order', 'pasta', 'salad', 'commit'],
     ['התוכנית שולחת **BEGIN: התריס של 1217 יורד.** הזמנה 1216 כבר אצל הטבח, והוא ממשיך לבשל אותה.', 'ההזמנה נכתבת, ומונחת על המגש. **המגש הוא הטיוטה.**', 'גם הפסטה על המגש. התריס סגור.', 'גם הסלט. ההזמנה שלמה, **והמטבח עדיין לא יודע ממנה.**', 'כל השורות עברו. התוכנית שולחת **COMMIT: התריס עולה, וכל המגש עובר במכה אחת.**'],
     ['אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'עדיין רק 1216', '1217 הגיעה, שלמה!'], 'BEGIN ואז COMMIT')
assert [len(t['kit']) for t in _c] == [0, 0, 0, 0, 3]
PEN('s-ok', 5, ('ring', '.tlk', 'g'))

CMAP('k-map', 'ממלאים יחד: מה המטבח ראה אחרי כל שורה?', ['begin', 'order', 'pasta', 'salad', 'commit'], 'לוודא שהבנו',
     'ארבע פעמים שום דבר חדש, ואז כל ההזמנה. **זה מה ש-`BEGIN` ו-`COMMIT` עושים יחד.**', 'לפני כל קליק, הכיתה עונה: **מה המטבח רואה עכשיו?**')
PEN('k-map', 4, ('brace', '.cmr[data-l="1"] .ckit', '.cmr[data-l="4"] .ckit', 'l', 'r'))
PEN('k-map', 5, ('ring', '.cmr[data-l="5"] .ckit .tks', 'g'))

SS('k-a1', 'שאלה 1: מתי שולחים BEGIN?',
   '<div class="half2">' + P('**א.** כשרוצים להתחיל הזמנה שלמה, לפני שמשהו מגיע למטבח?') + P('**ב.** כשרוצים שהמטבח יראה שלב אחר שלב?') + '</div>' +
   (P('**לפני השורה הראשונה של ההזמנה.**') if MODE == 'pdf' else ST(1, HW('לפני השורה הראשונה!', 33, 'b'), cls='bigans')) +
   ROW(CARD('<b class="ct">✔ עם BEGIN</b>' + P('התריס סגור. **המטבח לא רואה שלבים.** הוא יראה רק את התוצאה.'), 2),
       CARD('<b class="ct">✘ בלי BEGIN</b>' + P('החלון פתוח, וכל שורה עוברת לבד. **דווקא אז המטבח רואה שלב אחר שלב.**'), 3)), kick='תשובה ראשונה')
PEN('k-a1', 1, ('ring', '"א."', 'g'), ('und', '"לפני שמשהו מגיע למטבח?"', 'g'))
PEN('k-a1', 3, ('x', '.half2 p:nth-child(2)', 'r'))
SIDE('k-a1', 'begin', 4, 330, 'היא כבר כתבה. הוא עוד לא יכול לראות')

SS('k-a2', 'שאלה 2: מתי שולחים COMMIT?',
   P('״כשההזמנה גמורה, ואז הכול עובר במכה אחת?״') +
   (P('**כן. זה כל הרעיון.**') if MODE == 'pdf' else ST(1, HW('כן! זה כל הרעיון.', 33, 'g'), cls='bigans')) +
   ROW(CARD('<b class="ct">⏱️ מתי</b>' + P('**אחרי השורה האחרונה,** ורק אם כל השורות עברו.'), 2),
       CARD('<b class="ct">📦 מה קורה</b>' + P('כל המגש עובר יחד. **אין רגע שבו המטבח רואה חצי.** הטיוטה נסגרת.'), 3)), kick='תשובה שנייה')
SIDE('k-a2', 'commit', 4, 350)

SORTER('k-s0', 'מה המטבח רואה עכשיו?', 'תרגול: מה המטבח רואה?', 'הזמנה 1216 כבר במטבח. בכל שורה כתוב מה נשלח מהזמנה 1217. מה המטבח רואה?', ['רק 1216', 'גם חלק מ-1217', 'גם את כל 1217'],
       [('`BEGIN`, הזמנה', 0, 'התריס סגור. הכול על המגש.'), ('`BEGIN`, הזמנה, פסטה, סלט', 0, 'ההזמנה שלמה, אבל עוד לא נשלח COMMIT.'), ('`BEGIN`, הזמנה, פסטה, סלט, `COMMIT`', 2, 'COMMIT העביר הכול יחד.'),
        ('בלי `BEGIN`: הזמנה, פסטה', 1, 'החלון פתוח, וכל שורה עוברת מיד.')])
DRAG('k-d1', 'איפה מתחילים, ואיפה מסיימים?', 'תרגול: משלימים את ההתחלה ואת הסוף', 'הכול עבר בלי שגיאה. גררו כל פקודה למקום שלה.',
     ['⟦a⟧;', 'insert order;', 'insert pasta;', 'insert salad;', '⟦b⟧;'],
     [('BEGIN', 'מה קורה לפני שהשורה הראשונה נכתבת?', 'התריס יורד.', 'לפני השורה הראשונה, כדי שגם היא תהיה בטיוטה.'), ('COMMIT', 'הכול על המגש. מה עכשיו?', 'התריס עולה, והמגש עובר.', 'אחרי השורה האחרונה, כדי שהכול יעבור יחד.')],
     extra=['ROLLBACK', 'DELETE'], setup=None, story='הזמנה 1217 שוב. הפעם אתם כותבים את ההתחלה ואת הסוף.', result=_OK('המטבח ראה רק את 1216, **ואז את 1217, שלמה.**'), kick='גוררים')
MC1('k-m1', 'שאלה: רון שכח שורה', 'רון שכח לכתוב `COMMIT` בקוד. התוכנית שלחה `BEGIN`, את הזמנה 1217, פסטה וסלט. הכול עבר בלי שגיאה, והתוכנית נסגרה. מה המטבח רואה?',
    ['רק את 1216: ההזמנה החדשה לא נשמרה', 'גם את 1217, כי כל השורות עברו', 'גם את הסלט, השורה האחרונה שנשלחה'], '**שורה שעברה בתוך עסקה עדיין לא נשמרה.** רק COMMIT שומר. החיבור נסגר בלי COMMIT, ולכן הטיוטה התבטלה.')
RUNENV('e-tx1', 'הפעלה: אתם התוכנית', 'עכשיו אתם התוכנית', 'כל כפתור הוא פקודה שהתוכנית שולחת, בהילוך איטי. המסד אמיתי, והמסך מראה רק את הזמנה 1217.', 'tx.html', 1,
       'אם נלחץ על ההזמנה, הפסטה והסלט, ורק אז על COMMIT: מתי המטבח יראה את הפסטה?',
       [('לוחצים `BEGIN`, הזמנה, פסטה, סלט. **מסתכלים רק על מסך המטבח.**', 'אצל לידיה שלוש שורות מקווקוות. במטבח: שום דבר מ-1217.'),
        ('לוחצים `COMMIT`.', 'שלוש השורות מופיעות במטבח באותו רגע, והקו המקווקו נעלם.'),
        ('מתחילים מחדש, והפעם **בלי** `BEGIN`.', 'כל לחיצה מגיעה למטבח מיד, אחת אחת.')],
       '`BEGIN` קובע אם המטבח רואה כל לחיצה, או רק את התוצאה.', art=PLUG(('📱', 'הטאבלט של לידיה'), ('🛢️', 'המסד'), ('🍳', 'מסך המטבח')))

SS('t-commitdef', 'COMMIT: מה הוא עושה, ומה לא',
   TV(['COMMIT עושה', 'COMMIT לא עושה'], [['g|שומר את כל מה שבטיוטה, יחד', 'y|לא בודק שההזמנה שלמה'],
                                          ['g|מראה את השינוי לכל המשתמשים', 'y|לא בודק שהכמות הגיונית'],
                                          ['g|סוגר את העסקה', 'y|לא משאיר דרך חזרה: ROLLBACK כבר לא יעזור']]) +
   ST(4, TX('[[commit|COMMIT]] הוא **החתימה.** לפניה הכול טיוטה. אחריה זה מסמך. מי כן בודק? התוכנית, לפני שהיא שולחת אותו.'), cls='band tip'), kick='להגדיר')

PEN('t-commitdef', 2, ('ring', 'r1c2', 'r'))
PEN('t-commitdef', 4, ('und', '"החתימה."', 'r'))

# ------------------------------------------------------------------ C. ROLLBACK: the same code, another ending
SS('t-rbintro', 'אותה הזמנה, בערב שני: הפעם עם טעות',
   P('מתחילים מחדש, כאילו הזמנה 1217 עוד לא נשלחה. שולחן 4 ביקש **פסטה אחת וסלט אחד.** לידיה הקלידה בסלט **0 במקום 1,** ולחצה ״שלח למטבח״.') +
   FLOW([('▶️', 'BEGIN', 'פותחים טיוטה'), ('🧾', 'הזמנה', 'עוברת'), ('🍝', 'פסטה', 'עוברת'), ('🥗', 'סלט × 0', 'נעצר'), ('❓', 'ומה עכשיו?', '')]) +
   BAND('tip', 'לפני שממשיכים, כל אחד כותב לעצמו: **מה יש עכשיו בטיוטה?**', 6), kick='ROLLBACK')

PEN('t-rbintro', 4, ('ring', '.fs:nth-child(4) .fb', 'r'))
_r = SHUT('s-no', 'סיפור שלישי: הסלט נדחה, ובסוף ROLLBACK', ['begin', 'order', 'pasta', 'salad0', 'rollback'],
     ['**BEGIN: התריס יורד.** כמו קודם.', 'ההזמנה על המגש.', 'גם הפסטה על המגש.', 'לידיה הקלידה 0 במקום 1. **המסד עונה: שגיאה.** על המגש נשארה חצי הזמנה.', 'התוכנית קוראת את השגיאה, ושולחת **ROLLBACK: כל המגש נזרק,** גם מה שהצליח. רק אז התריס עולה.'],
     ['אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'ערב שקט. רק 1216'], 'BEGIN ואז ROLLBACK')
assert [len(t['me']) for t in _r] == [0, 1, 2, 2, 0] and not any(t['kit'] for t in _r) and not _r[3]['ok']
SS('r-toon', 'מה קרה כאן, משני צידי התריס',
   ('' if MODE == 'pdf' else f'<div class="toonmid">{TN("rollback", 500)}</div>') +
   ROW(CARD('<b class="ct">בצד של לידיה</b>' + P('הסלט נדחה. **התוכנית זרקה את כל המגש,** גם את ההזמנה והפסטה שכבר היו עליו.'), 1), CARD('<b class="ct">בצד של המטבח</b>' + P('התריס היה סגור עד שהמגש התרוקן. **הטבח לא בישל כלום מ-1217, ולא יודע שמשהו קרה.**'), 2)), kick='לסכם את הסיפור')

# ------------------------------------------------------------------ C2. how does the system know to take the ROLLBACK road? (Shay's question, 28.12.2026)
_CK = SQL_T['order_items'].split('\n'); assert '  quantity INTEGER NOT NULL CHECK (quantity >= 1),' in _CK
_CKL = [_CK[0], '  ...', _CK[4], '  ...', _CK[-1]]
SS('k-rule', 'איך המסד יודע שכמות 0 היא טעות?',
   P('כי כתבנו לו. כשיצרנו את הטבלה, כתבנו ליד העמודה `quantity` כלל: **כמות של 1 לפחות.** המסד בודק אותו בכל שורה שמגיעה.') +
   (f'<pre class="pcode" dir="ltr">{_html.escape(chr(10).join(_CKL))}</pre>' + TABLE(['הגיעה כמות', 'עומדת בכלל?', 'המסד עונה'], [['1', 'כן', '✔ נכתב'], ['0', 'לא', '✘ שגיאה']]) if MODE == 'pdf' else
    f'<div class="krule"><pre dir="ltr">{_html.escape(chr(10).join(_CKL))}</pre>' + TV(['הגיעה כמות', 'עומדת בכלל?', 'המסד עונה'], [['1', 'כן', 'g|✔ נכתב'], ['0', 'לא', 'r|✘ שגיאה']], n0=2) + '</div>') +
   BAND('dg', '**המסד לא מבין בסלטים.** הוא משווה מספר לכלל, ועונה: עבר, או שגיאה.', 4), kick='איך המערכת יודעת')
PEN('k-rule', 1, ('ring', '"CHECK (quantity >= 1)"', 'r'), ('note', '"CHECK (quantity >= 1)"', 'right', 'זה הכלל', 26, 'r'))
PEN('k-rule', 3, ('ring', 'r2c3', 'r'))

_q = _sq3.connect(':memory:', isolation_level=None); _q.executescript(W); _q.execute('PRAGMA foreign_keys = ON'); _q.execute(_CMD['order'])
def _ASK(sql):
    try: _q.execute(sql); return 'ok'
    except _sq3.Error as e: return str(e)
_EM = _ASK(_CMD['salad0']); assert _EM == 'CHECK constraint failed: quantity >= 1'
_TALK = [('BEGIN;', '✔ נפתחה עסקה', 'g'), ('INSERT ... (1217);', '✔ נכתבה שורה', 'g'), ('INSERT ... (pasta, 1);', '✔ נכתבה שורה', 'g'), ('INSERT ... (salad, 0);', '✘ ' + _EM, 'r')]
SS('k-talk', 'המסד עונה על כל פקודה',
   (TABLE(['התוכנית של רון שולחת', 'המסד עונה'], [[f'`{_html.escape(a)}`', b] for a, b, c in _TALK] + [['`ROLLBACK;`', '✔ העסקה בוטלה']]) if MODE == 'pdf' else
    '<div class="ktalk"><b>💻 התוכנית שולחת</b><b>🛢️ המסד עונה</b>' + ''.join(
      (f'<code dir="ltr" class="l{i}">{_html.escape(a)}</code>' if i == 0 else ST(i + 1, f'<code dir="ltr" class="l{i}">{_html.escape(a)}</code>')) + ST(i + 1, f'<span class="{c}"{" dir=ltr" if c == "r" else ""}>{b}</span>' + ('<small>הכלל נשבר: 1 לפחות</small>' if c == 'r' else ''), cls='an') for i, (a, b, c) in enumerate(_TALK)) +
      ST(5, HW('התוכנית קוראת את התשובה: שגיאה!', 28, 'r'), cls='rd') +
      ST(6, '<code dir="ltr" class="l4 x">ROLLBACK;</code>') + ST(6, '<span class="g">✔ העסקה בוטלה</span>', cls='an') + '</div>') +
   ST(7, TX('**המסד עונה. התוכנית בוחרת, לפי מה שרון כתב מראש.** המסד לא שולח ROLLBACK, ולא מחליט.'), cls='band dg'), kick='איך המערכת יודעת')
PEN('k-talk', 4, ('ring', '.an .r', 'r'))
PEN('k-talk', 7, ('und', '"המסד עונה. התוכנית בוחרת, לפי מה שרון כתב מראש."', 'r'))

_PY = [('begin', 'send BEGIN'), ('try', 'try:'), ('o', '    send INSERT order'), ('p', '    send INSERT pasta'), ('s', '    send INSERT salad'), ('c', '    send COMMIT'), ('e', 'except error:'), ('r', '    send ROLLBACK'), ('m', '    show "fix the salad"')]


def ROAD(sid, h, kick, notes, rule, off):  # off = the class of the road: what turns grey, and when
    """Ron's code, the same in both evenings; the pencil walks the road that was taken."""
    S(sid, h, h, (TABLE(['מה קורה'], [[t] for t in notes]) if MODE == 'pdf' else
      f'<div class="road {off}"><div class="rcode" dir="ltr">' + ''.join(f'<code class="q{k}{" b" if k in ("begin",) else " c" if k == "c" else " x" if k == "r" else ""}">{_html.escape(t)}</code>' for k, t in _PY) + '</div><div class="rnote">' +
      ''.join(ST(i + 1, f'<p>{TX(t)}</p>') for i, t in enumerate(notes)) + '</div></div>') + ST(len(notes) + 1, TX(rule), cls='band dg'), kick=KICK(kick))


ROAD('t-code', 'הקוד של רון, בערב שבו הכול עבר', 'המסלול הירוק',
     ['`try` פירושו ״תנסה״. **שולחים שורה, וקוראים את התשובה של המסד.**', 'שלוש פעמים התשובה היא ✔. אחרי כל ✔ יורדים לשורה הבאה.', 'הגענו לשורה של **COMMIT,** כי כל השורות שמעליה עברו.', '`except` פירושו ״ואם הייתה שגיאה״. לא הייתה, ולכן **מדלגים על החלק הזה.**'],
     'COMMIT כתוב אחרי כל השורות. **מגיעים אליו רק אם אף אחת מהן לא נכשלה.**', 'green')
PEN('t-code', 1, ('hl', '.qbegin', '#9cc4ff'), ('hl', '.qtry'))
PEN('t-code', 2, ('tick', '.qo'), ('tick', '.qp'), ('tick', '.qs'))
PEN('t-code', 3, ('ring', '.qc', 'g'))
PEN('t-code', 4, ('brace', '.qe', '.qm', 'r', 'k'))
ROAD('t-code2', 'אותו קוד בדיוק, בערב שבו הסלט נדחה', 'המסלול האדום',
     ['ההזמנה והפסטה עברו. עד כאן, אותו מסלול.', 'הסלט, כמות 0. **המסד עונה: שגיאה.**', '**ברגע שיש שגיאה, הקוד קופץ מיד אל `except`.** הוא לא ממשיך לשורה הבאה.', 'לכן **COMMIT לא נשלח. קפצנו מעליו.** במקומו נשלח ROLLBACK.', 'לידיה רואה הודעה על המסך: לתקן את כמות הסלט, ולשלוח שוב.'],
     '**המסד עונה. התוכנית בוחרת, לפי מה שרון כתב מראש.** שני הסופים כתובים, ובכל הזמנה קורה רק אחד.', 'red')
PEN('t-code2', 1, ('tick', '.qbegin'), ('tick', '.qo'), ('tick', '.qp'))
PEN('t-code2', 2, ('ring', '.qs', 'r'))
PEN('t-code2', 3, ('hop', '.qs', '.qe', 'r'))
PEN('t-code2', 4, ('x', '.qc', 'r'), ('hl', '.qr', '#ffb3a6'))
PEN('t-code2', 5, ('hl', '.qm'))

_q3 = [_ASK(_CMD['salad0']), _ASK(_II6(32, 99, 1, 50)), _ASK(_II6(33, 1, 10, 62))]
assert 'CHECK' in _q3[0] and 'FOREIGN KEY' in _q3[1] and _q3[2] == 'ok', _q3
SS('k-know', 'ואילו טעויות המערכת לא תתפוס?',
   TV(['לידיה הקלידה', 'יש כלל בטבלה?', 'המסד עונה', 'הסוף'],
      [['סלט × 0', 'כמות 1 לפחות', 'r|✘ שגיאה', 'r|`ROLLBACK`'], ['מנה מספר 99, שלא קיימת', 'כל מנה חייבת להופיע בתפריט', 'r|✘ שגיאה', 'r|`ROLLBACK`'], ['פסטה × 10, במקום 1', 'y|אין', 'g|✔ נכתב', 'y|`COMMIT`. המטבח מבשל 10']]) +
   ST(4, TX('**המערכת תופסת רק טעות שכתבנו עליה כלל.** רוצים לתפוס גם 10 פסטות? מבקשים מרון: ״מעל 8 יחידות, לשאול את המלצרית״. זו דרישה, ואת הדרישות כותב מנתח המערכות.'), cls='band dg'), kick='הגבול של המערכת')
PEN('k-know', 3, ('ring', 'r3c2', 'r'), ('ring', 'r3c4', 'r'))
PEN('k-know', 4, ('und', '"המערכת תופסת רק טעות שכתבנו עליה כלל."', 'r'))
_q4 = [_ASK(_II6(34, 1, 3, 62)), _ASK(_II6(35, 99, 1, 62)), _ASK(_II6(36, 2, -2, 44)), _ASK("INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at) VALUES (1218, 6, 26, 3, '2026-11-27 21:20')")]
assert _q4[0] == 'ok' and _q4[3] == 'ok' and 'FOREIGN' in _q4[1] and 'CHECK' in _q4[2], _q4
SORTER('k-s2', 'לאיזה סוף הקוד יגיע?', 'תרגול: לאיזה סוף הקוד יגיע?', 'הכללים בטבלה: כמות 1 לפחות, והמנה והשולחן חייבים להיות קיימים. מה יקרה לכל טעות?', ['COMMIT', 'ROLLBACK'],
       [('הסלט הוקלד עם כמות 2-'.replace('2-', 'מינוס 2'), 1, 'הכלל: 1 לפחות. שגיאה.'), ('הזמינו 2 פסטות, והוקלד 3', 0, '3 עומד בכלל. המסד לא יודע מה הזמינו.'), ('מנה 99, שלא קיימת בתפריט', 1, 'הכלל: מנה חייבת להיות קיימת.'),
        ('ההזמנה של שולחן 4 נרשמה לשולחן 6, שגם הוא קיים', 0, 'שני השולחנות קיימים. המסד מקבל.')])

_mid = 'INSERT ...;\nINSERT ...;\nINSERT ...;'
SS('k-fork', 'מסכמים: אותה התחלה, שני סופים',
   (TABLE(['הכול עבר', 'משהו נכשל'], [['BEGIN, שלוש שורות, COMMIT', 'BEGIN, שלוש שורות, ROLLBACK']]) if MODE == 'pdf' else
    '<div class="kfork"><div class="kfk"><b>✔ הכול עבר</b><pre dir="ltr"><span class="b">BEGIN;</span>\n' + _mid + '\n<span class="c">COMMIT;</span></pre>' + ST(2, TX('**שומרים.** המטבח רואה את כולה.'), cls='kfs g') + '</div>'
    '<div class="kfk"><b>✘ משהו נכשל</b><pre dir="ltr"><span class="b">BEGIN;</span>\n' + _mid.rstrip() + ' ✘\n<span class="x">ROLLBACK;</span></pre>' + ST(3, TX('**זורקים.** המטבח לא רואה אותה.'), cls='kfs r') + '</div></div>') +
   ST(4, TX('**שני הסופים כתובים בקוד מראש. בכל הזמנה נשלח רק אחד מהם:** או `COMMIT`, או `ROLLBACK`.'), cls='band dg'), kick='לראות את ההבדל')
PEN('k-fork', 1, ('note', '.kfk:nth-child(1) .b', 'right', 'זהה', 24, 'b'), ('note', '.kfk:nth-child(2) .b', 'right', 'זהה', 24, 'b'))
PEN('k-fork', 2, ('ring', '.kfk .c', 'g'))
PEN('k-fork', 3, ('ring', '.kfk .x', 'r'))
PEN('k-fork', 4, ('und', '"נשלח רק אחד מהם:"', 'r'))

SS('k-a3', 'שאלה 3: ROLLBACK ביחד עם COMMIT, או לבד?',
   (P('**לבד. במקום COMMIT, אף פעם לא ביחד.**') if MODE == 'pdf' else ST(1, HW('לבד. במקום COMMIT.', 33, 'r'), cls='bigans')) +
   ROW(CARD('<b class="ct">🤔 ולמה הן שתי פקודות?</b>' + P('כי אלה שתי תשובות הפוכות לשאלה אחת: ״להעביר את המגש?״ **COMMIT אומר כן. ROLLBACK אומר לא.**'), 2),
       CARD('<b class="ct">🔒 ולמה לא שתיהן?</b>' + P('הראשונה שמגיעה **מפנה את המגש.** לשנייה כבר אין על מה לפעול.'), 3)), kick='תשובה שלישית')
SIDE('k-a3', 'huppa', 4, 350)

def _BOTH(a, b):
    f = os.path.join(_tf.mkdtemp(), 'q.db'); c = _sq3.connect(f, isolation_level=None); c.executescript(W)
    for k in ['begin', 'order', 'pasta', 'salad', a]: c.execute(_CMD[k])
    try: c.execute(_CMD[b]); raise AssertionError('should fail')
    except _sq3.OperationalError as e: assert 'no transaction is active' in str(e), e
    n = c.execute('SELECT COUNT(*) FROM order_items WHERE order_id = 1217').fetchone()[0]; c.close(); return n
assert (_BOTH('commit', 'rollback'), _BOTH('rollback', 'commit')) == (2, 0)
SS('k-both', 'ומה אם בכל זאת שולחים את שתיהן?',
   P('על המגש הזמנה 1217 השלמה: **פסטה אחת וסלט אחד.** שולחים שתי פקודות סיום, זו אחרי זו.') +
   TV(['נשלח קודם', 'ואחריו', 'מה קרה לטיוטה', 'מה נשאר במסד'], [['`COMMIT`', '`ROLLBACK`', 'נשמרה. לשנייה אין מה לבטל', 'g|ההזמנה, הפסטה והסלט'], ['`ROLLBACK`', '`COMMIT`', 'נזרקה. לשנייה אין מה לשמור', 'y|כלום']]) +
   ST(3, TX('בדקנו על המסד שלנו: **הפקודה השנייה מקבלת שגיאה, ״אין עסקה פתוחה״,** ולא משנה דבר. רוצים עוד עסקה? מתחילים ב-`BEGIN` חדש.'), cls='band tip'), kick='לנסות לשבור')
PEN('k-both', 1, ('ring', 'r1c1', 'g'), ('x', 'r1c2', 'r'))
PEN('k-both', 2, ('ring', 'r2c1', 'r'), ('x', 'r2c2', 'r'))

SS('k-see', 'אז מי רואה את הזמנה 1217, ומתי?',
   TV(['הרגע', 'מי ששולח אותה', 'המטבח'],
      [['אחרי `BEGIN`, תוך כדי כתיבה', 'g|✔ רואה, על המגש', 'r|✘ לא, התריס סגור'], ['אחרי `COMMIT`', 'g|✔ רואה', 'g|✔ רואה, את כולה'], ['אחרי `ROLLBACK`', 'r|✘ לא במסד. הרשימה נשארה על המסך שלה', 'r|✘ לא, ולא ידע שהייתה']]) +
   ST(4, TX('**רק בזמן הטיוטה שני הצדדים רואים דברים שונים.** ואחרי ROLLBACK? לידיה מתקנת את הכמות ברשימה שעל המסך, ושולחת שוב.'), cls='band dg'), kick='הכול בטבלה אחת')
PEN('k-see', 1, ('ring', 'r1c2', 'g'), ('ring', 'r1c3', 'r'))
PEN('k-see', 4, ('und', '"רואים דברים שונים."', 'r'))

SORTER('k-s1', 'COMMIT, ROLLBACK, או אף אחת?', 'תרגול: מה השורה הבאה?', 'בכל השורות `BEGIN` כבר נשלח. איזו פקודה התוכנית שולחת עכשיו?', ['COMMIT', 'ROLLBACK', 'אף אחת'],
       [('הזמנה, פסטה וסלט עברו', 0, 'ההזמנה שלמה: שומרים.'), ('הסלט נדחה', 1, 'משהו נכשל: זורקים הכול.'), ('כבר נשלח `COMMIT`', 2, 'המגש כבר עבר. אין מה לסיים.'),
        ('ההזמנה עברה, הפסטה נדחתה, הסלט עוד לא נשלח', 1, 'מספיק כישלון אחד.')])
DRAG('t-d1', 'שני ערבים, שני סופים', 'תרגול: גוררים את הסוף הנכון', 'השלימו את שני הקודים.',
     ['-- evening 1: everything passed', 'BEGIN;', 'insert order, pasta, salad;', '⟦a⟧;', '-- evening 2: the salad was rejected', '⟦b⟧;', 'insert order, pasta, salad;  -- error', '⟦c⟧;'],
     [('COMMIT', 'הכול עבר. מה עושים עם המגש?', 'מעבירים אותו.', 'הכול עבר, ולכן שומרים.'), ('BEGIN', 'איך מתחילים כל עסקה?', 'התריס יורד.', 'ההתחלה תמיד זהה.'),
      ('ROLLBACK', 'משהו נדחה. מה עושים עם המגש?', 'זורקים הכול.', 'במקום COMMIT, לא יחד איתו.')],
     extra=['DELETE'], setup=None, result=_OK('שני ערבים, שני סופים.'), kick='גוררים')
MC1('k-m2', 'שאלה: מה נשאר?', 'נשלחו לפי הסדר: `BEGIN`, הזמנה (עברה), פסטה (עברה), סלט (נדחה), `ROLLBACK`. כמה שורות של ההזמנה נשארו במסד?',
    ['אף אחת', 'שתיים: ההזמנה והפסטה', 'שלוש'], '**ROLLBACK זורק מהמגש גם את מה שהצליח.** ההזמנה והפסטה עברו, אבל רק בטיוטה.')
SS('t-rbdef', 'ROLLBACK: חוזרים עד BEGIN',
   '<div class="tl" dir="rtl">' + ''.join(ST(1 + i, f'<span class="{k}">{TX(a)}</span><small>{TX(b)}</small>', cls='tlp') for i, (a, b, k) in enumerate([
       ('`BEGIN`', 'נקודת החזרה', 'b'), ('הזמנה', 'בטיוטה', 'y'), ('פסטה', 'בטיוטה', 'y'), ('✘ סלט', 'נדחה', 'r'), ('`ROLLBACK`', 'חוזרים לנקודה', 'r')])) + '</div>' +
   ST(6, TX('[[rollback|ROLLBACK]] לא מבטל ״את הפקודה האחרונה״. **הוא מבטל את כל מה שנכתב במסד מאז `BEGIN`.** לכן `BEGIN` חשוב: הוא קובע לאן חוזרים.'), cls='band dg'), kick='להגדיר')

PEN('t-rbdef', 5, ('arr', '.tlp:nth-child(5) span', '.tlp:nth-child(1) span', 'r', -.22))
PEN('t-rbdef', 6, ('und', '"מאז"', 'r'))
RUNENV('e-tx2', 'הפעלה: לזרוק הכול', 'זורקים הכול, והמטבח לא יודע', 'שוב אתם התוכנית. באמצע השליחה של 1217 התגלתה שגיאה, וצריך לזרוק הכול ולהתחיל נקי.', 'tx.html', 3,
       'אחרי `BEGIN`, הזמנה ופסטה, לוחצים `ROLLBACK`. כמה שורות יישארו אצל לידיה?',
       [('פותחים טיוטה, ומכניסים הזמנה ופסטה.', 'שתי שורות מקווקוות אצל לידיה. במטבח אין 1217.'),
        ('לוחצים `ROLLBACK`.', 'אפס שורות, בשני המסכים.'),
        ('מנסים `ROLLBACK` פעם נוספת.', 'נדחה: אין טיוטה פתוחה, ולכן אין מה לבטל.')],
       'המטבח לא ראה הזמנה ולא ראה ביטול. מבחינתו לא קרה כלום.', art=PLUG(('📱', 'הטאבלט של לידיה'), ('🛢️', 'המסד'), ('🍳', 'מסך המטבח')))

if MODE != 'pdf':
    SS('t-mail', 'הסועד מתחרט אחרי COMMIT: כבר מאוחר', P('הזמנה 1217, פסטה וסלט, נשמרה ועברה למטבח. דקה אחר כך הסועד מבטל, והתוכנית שולחת ROLLBACK.') + f'<div class="toonmid">{TN("mailbox", 430)}</div>' +
       BAND('dg', '**אין טיוטה פתוחה, ולכן אין מה לבטל.** שתי המנות נשארות. כדי לבטל אותן רושמים פעולה חדשה: ביטול, לפי נוהל העסק.', 1), kick='מה ROLLBACK לא יכול')
SS('t-delete', 'ROLLBACK איננו DELETE',
   ROW(CARD('<b class="ct">↩️ ROLLBACK</b>' + UL(['מבטל טיוטה שעוד לא נשמרה', 'אף משתמש אחר לא ראה אותה', 'לא משאיר שום סימן'], 1, 'blt'), 1),
       CARD('<b class="ct">🗑️ DELETE</b>' + UL(['מוחק שורה שכבר נשמרה', 'ייתכן שהמטבח כבר התחיל לבשל אותה', 'הוא עצמו פעולה, ואפשר לתעד אותה'], 4, 'blt'), 4)) +
   BAND('dg', '**המטבח כבר ראה? ROLLBACK כבר לא מתאים.** רושמים פעולה עסקית חדשה: ביטול מנה, עם שם ושעה.', 7), kick='להבדיל')

PEN('t-delete', 3, ('und', '"אף משתמש אחר לא ראה אותה"', 'g'))
PEN('t-delete', 5, ('und', '"ייתכן שהמטבח כבר התחיל לבשל אותה"', 'r'))
_b = SHUT('r-bad', 'ומה אם שולחים COMMIT למרות הכישלון?', ['begin', 'order', 'pasta', 'salad0', 'commit'],
     ['התריס יורד.', 'ההזמנה על המגש.', 'הפסטה על המגש.', 'המסד עונה: שגיאה. **אבל רון לא כתב מה עושים בשגיאה,** והקוד ממשיך לשורה הבאה.', '**COMMIT שומר את מה שיש על המגש.** הוא לא יודע שחסר סלט. יש מסדים שמבטלים הכול במצב כזה, אבל לא סומכים על זה: כותבים את שני המסלולים.'],
     ['אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'אצלי רק 1216', 'רק פסטה? טוב, מתחיל'], 'המלכודת')
assert len(_b[-1]['kit']) == 2
SS('t-crash', 'ואם לא הגיע לא COMMIT ולא ROLLBACK?',
   TV(['מה קרה', 'מה המסד עושה', 'מה המטבח רואה'], [['הטאבלט נכבה לפני `COMMIT`', 'מבטל את הטיוטה לבד', 'g|לא את ההזמנה הזאת'], ['החיבור למסד נסגר לפני `COMMIT`', 'מבטל את הטיוטה לבד', 'g|לא את ההזמנה הזאת'],
                                                   ['הטאבלט נכבה אחרי `COMMIT`', 'שום דבר. כבר נשמר', 'g|הזמנה שלמה']]) +
   ST(4, TX('**עסקה שלא קיבלה `COMMIT` לא נשמרת.** זו ברירת המחדל הבטוחה: בספק, לא קרה כלום.'), cls='band tip'), kick='תקלות')

PEN('t-crash', 1, ('und', '"לפני"', 'r'))
PEN('t-crash', 3, ('und', '"אחרי"', 'g'))

RUNENV('e-tx3', 'הפעלה: לשבור, ואז להגן', 'שוברים את המערכת, ואז מגינים עליה', 'מי שיודע לגרום לתקלה יודע גם לבדוק שהיא לא תקרה.', 'tx.html', 2,
       'הסלט נדחה. יש שתי דרכים שבהן המטבח בכל זאת יראה פסטה בלי סלט. מי מוצא את שתיהן?',
       [('משימה 2: גורמים לחצי הזמנה, אחרי שהסלט נדחה.', 'דרך אחת: בלי `BEGIN`. דרך שנייה: עם `BEGIN`, ואז `COMMIT` למרות הדחייה.'),
        ('משימה 4: מכבים את הטאבלט באמצע, והמטבח נשאר ריק.', 'עם `BEGIN` ובלי `COMMIT`, המסד מבטל את הטיוטה לבד.')],
       'חצי הזמנה נוצרת רק כשאף אחד לא פתח טיוטה, או כשמישהו שמר אותה למרות הכישלון.', art=PLUG(('📱', 'הטאבלט של לידיה'), ('🔌', 'נכבה'), ('🍳', 'מסך המטבח')))


_v = _SNAP(['begin', 'order', 'pasta', 'salad', 'commit']); _u = _SNAP(['begin', 'order', 'pasta', 'salad0', 'rollback']); _n = lambda t, w: str(max(0, len(t[w]) - 1))
assert [(_n(t, 'me'), _n(t, 'kit')) for t in _v[2:]] == [('1', '0'), ('2', '0'), ('2', '2')] and (_n(_u[-1], 'me'), _n(_u[-1], 'kit')) == ('0', '0')
SS('t-live', 'בדקנו: שני חיבורים למסד, אותה שאלה',
   P('חיבור הוא מסך אחד שמדבר עם המסד. שני חיבורים, של לידיה ושל המטבח, שואלים אחרי כל שורה: **כמה מנות יש בהזמנה 1217?** בסוף יהיו בה שתיים, פסטה וסלט.') + '<pre class="kqs" dir="ltr">SELECT COUNT(*) FROM order_items WHERE order_id = 1217</pre>' +
   TV(['מה נשלח', 'החיבור של לידיה', 'החיבור של המטבח'], [['אחרי הפסטה', 'g|' + _n(_v[2], 'me'), 'r|' + _n(_v[2], 'kit')], ['אחרי הסלט', 'g|' + _n(_v[3], 'me'), 'r|' + _n(_v[3], 'kit')], ['אחרי `COMMIT`', 'g|' + _n(_v[4], 'me'), 'g|' + _n(_v[4], 'kit')], ['ובערב השני, אחרי `ROLLBACK`', 'y|0', 'y|0']]) +
   ST(5, TX('**אותה שאלה, באותו רגע, ושתי תשובות שונות.** זו הטיוטה.'), cls='band tip'), kick='למי שרוצה הוכחה')
PEN('t-live', 2, ('ring', 'r2c3', 'r'))

# ------------------------------------------------------------------ D. practice, from easy to hard
SORTER('t-s2', 'COMMIT או ROLLBACK?', 'תרגיל 1: איך מסיימים כל מצב?', 'בעסקים שונים, אותה החלטה. בחרו.', ['COMMIT', 'ROLLBACK'],
       [('חנות: החיוב בכרטיס נדחה, אחרי שהמוצר כבר ירד מהמלאי בטיוטה', 1, 'אחרת המלאי ירד בלי מכירה.'),
        ('טיסה: המושב נשמר לנוסע והתשלום אושר', 0, 'שתי הפעולות הצליחו: שומרים.'),
        ('בנק: ההורדה הצליחה, חשבון היעד סגור', 1, 'אחרת הכסף נעלם.'),
        ('ביסטרו: ההזמנה וכל המנות נכתבו בהצלחה', 0, 'הכול עבר.'),
        ('ספרייה: ההשאלה נרשמה, ועדכון הספר ל״מושאל״ נכשל', 1, 'אחרת הספר יושאל פעמיים.')])

ORDER('t-o1', 'הזמנת כרטיס לקולנוע', 'תרגיל 2: מסדרים עסקה', 'סדרו כך שלא נחייב כרטיס לפני שהמושב שמור לנו בטיוטה.',
      [('`BEGIN`', 'פותחים לפני הפעולה הראשונה.'), ('מסמנים את המושב כתפוס', 'בתוך הטיוטה: אחרים עוד לא רואים.'), ('מחייבים את הכרטיס', 'מחוץ למסד. חיוב שאושר לא מתבטל ב-ROLLBACK, אלא בזיכוי.'),
       ('בודקים שהחיוב אושר', 'לפני ההחלטה.'), ('`COMMIT`', 'רק אחרי שהכול הצליח. אחרת ROLLBACK.')],
      story='בקולנוע, מושב תפוס בלי תשלום הוא הפסד, ותשלום בלי מושב הוא תלונה.', hint='חשבו: מה חייב להיות ידוע לפני שמחליטים לשמור?')

COMPOSE('t-explain', 'מסבירים לאולאף', 'תרגיל 3: מסבירים בלי מילה אחת של SQL', 'אולאף, הבעלים, שואל: ״למה לשלם למפתח על הדבר הזה?״ בחרו את ההסבר הטוב.',
        [('מה זה עושה', [('הזמנה נשמרת כולה, או בכלל לא.', 2, 'בלי מונחים, ובדיוק.'), ('זה מריץ COMMIT ו-ROLLBACK.', 0, 'אולאף לא יודע מה זה.'), ('זה משפר את המסד.', 0, 'איך? במה?')]),
         ('מה זה מונע', [('מטבח שמכין חצי הזמנה, וחשבון שיוצא חסר.', 2, 'סיכון עסקי שהוא מכיר.'), ('באגים.', 0, 'כללי מדי.'), ('בעיות ביצועים.', 0, 'לא קשור.')]),
         ('איך בודקים', [('מכניסים בכוונה מנה שגויה, ומוודאים שבמטבח אין כלום.', 2, 'בדיקה שאולאף יכול לראות בעיניים.'), ('סומכים על המפתח.', 0, 'לא בדיקה.'), ('מריצים את המערכת פעם אחת.', 1, 'אם הכול תקין, לא בודקים את הכישלון.')])],
        story='שאלה אמיתית של בעל עסק.', out_label='התשובה לאולאף')


SORTER('t-myths', 'נכון או לא נכון?', 'תרגיל 4: נכון או לא נכון?', 'ארבע אמירות ששומעים הרבה. אילו מהן נכונות?', ['נכון', 'לא נכון'],
       [('ROLLBACK מבטל רק את הפקודה האחרונה', 1, 'הוא מבטל את כל העסקה, מאז BEGIN.'), ('COMMIT בודק שההזמנה שלמה', 1, 'הוא שומר את מה שיש, גם אם חסר.'),
        ('בתוך עסקה, עד COMMIT, רק מי שכותב רואה את השורות', 0, 'זו הטיוטה.'), ('ROLLBACK לא נוגע במה שכבר נשמר', 0, 'הוא פועל רק על טיוטה פתוחה.')])

_A3 = [('BEGIN', 'לפני השורה הראשונה', 'מכאן המטבח לא רואה את ההזמנה הזאת.', 'b'), ('COMMIT', 'אחרי השורה האחרונה', 'המסד ענה ✔ על הכול: נשמר ונראה, במכה אחת.', 'g'), ('ROLLBACK', 'במקום COMMIT', 'המסד ענה ״שגיאה״: הכול נזרק, מאז BEGIN.', 'r')]
SS('t-sum', 'שלוש השאלות, והתשובות. ומי מחליט?',
   (TABLE(['הפקודה', 'מתי שולחים', 'מה קורה'], [[a, b, c] for a, b, c, z in _A3]) if MODE == 'pdf' else
    '<div class="qq3">' + ''.join(ST(i + 1, f'<b class="{z}" dir="ltr">{a}</b><div class="qqa">' + HW(b.replace(' השורה ', ' השורה|'), 25, z, anc='c') + f'</div><p>{TX(c)}</p>', cls='qq') for i, (a, b, c, z) in enumerate(_A3)) + '</div>') +
   ST(4, TX('ומי מחליט? **המסד עונה. התוכנית בוחרת, לפי מה שרון כתב מראש.** הכול עבר: COMMIT. משהו נכשל: ROLLBACK.'), cls='band dg'), kick='לפני ההפסקה')

SS('br-1', 'הפסקה', '<div class="brk"><span>☕</span><p>' + TX('בזמן ההפסקה: חשבו על פעולה אחת בעבודה שלכם שחייבת לקרות **כולה או בכלל לא.** אחרי ההפסקה נשמע שלוש דוגמאות.') + '</p></div>')


# ------------------------------------------------------------------ whose order is it: the same tag on every slide that uses order 1217 without saying so
def OTAG(ids, typed=''):
    for i in ids: _find(i)['h'] += f'<span class="ordt">🧾 הזמנה 1217 · שולחן 4 · פסטה אחת וסלט אחד{typed}</span>'
if MODE != 'pdf':
    OTAG(('s-ok', 't-code', 't-crash', 'k-see', 'k-fork'))
    OTAG(('s-no', 'k-talk', 't-code2', 't-rbdef', 'r-bad', 'k-rule'), ' <b>(הוקלד 0)</b>')
