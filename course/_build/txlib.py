# meeting 6: the transaction script runs on a real SQLite file, two connections (the tablet and the kitchen screen)
# ------------------------------------------------------------------ the real database behind the tables
_IO6 = "INSERT INTO orders (order_id, table_no, waiter_id, shift_id, opened_at) VALUES (1217, 4, 26, 3, '2026-11-27 21:15')"
_II6 = lambda i, d, q, p: f"INSERT INTO order_items (item_id, order_id, dish_id, quantity, price_paid) VALUES ({i}, 1217, {d}, {q}, {p})"
_CMD = {'begin': 'BEGIN', 'order': _IO6, 'pasta': _II6(30, 1, 1, 62), 'salad0': _II6(31, 2, 0, 44), 'salad': _II6(31, 2, 1, 44), 'fish': _II6(32, 3, 1, 96), 'commit': 'COMMIT', 'rollback': 'ROLLBACK'}
_LBL = {'begin': '`BEGIN`', 'order': 'הזמנה 1217', 'pasta': 'פסטה × 1', 'salad0': 'סלט × 0', 'salad': 'סלט × 1', 'fish': 'דג × 1', 'commit': '`COMMIT`', 'rollback': '`ROLLBACK`', 'crash': 'הטאבלט נכבה', 'skip': 'דג × 1'}
_STT = {'begin': '✔ נפתחה עסקה', 'commit': '✔ נשמר', 'rollback': '✔ בוטל', 'crash': '⚡ החיבור נפסק', 'skip': 'לא נשלחה: התוכנית נעצרה אחרי השגיאה'}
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
    wide = sum(len(re.sub(r'<[^>]+>', '', c)) for r in rows for c in r) / max(1, len(rows))
    few = (' midf' if len(rows) <= 6 and wide < 120 else '') if len(rows) > 4 or wide > 95 else (' few few2' if len(rows) <= 2 and wide < 80 else ' few')
    return f'<table class="tbl2 tv{few}"><tr>{h}</tr>{b}</table>'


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




def _END(script):
    return _SIM(script)[-1]["kit"]
