# Meetings 7 and 8: small building blocks for the slides (mock windows, card rows, stage nodes, results that really come from SQLite).
import sqlite3 as _sq3, tempfile as _tf


def SS(sid, h, body, kick=None, cls=''):
    S(sid, h, h, body, kick=KICK(kick) if kick else None, cls=cls)


SRC = lambda links: '<div class="srcl">מקור: ' + ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in links) + '</div>'
_OK = lambda t: f'<div class="dmsg">✔ {TX(t)}</div>'


def T3(items, n0=1):
    """Two to four cards in a row. items: (emoji or code, title, text, t1 blue | t2 green | t3 red)."""
    if MODE == 'pdf':
        return '<ul class="pl">' + ''.join(f'<li><b>{TX(b)}:</b> {TX(c)}</li>' for a, b, c, k in items) + '</ul>'
    return f'<div class="tx3 n{len(items)}">' + ''.join(ST(n0 + i, f'<code>{a}</code><b>{TX(b)}</b><small>{TX(c)}</small>', cls='txc ' + k) for i, (a, b, c, k) in enumerate(items)) + '</div>'


def NC(items, n0=1):
    """A short story in frames. items: (hour or label, emoji, text, r | y | g | b)."""
    if MODE == 'pdf':
        return '<ol class="steps">' + ''.join(f'<li><b><bdi>{a}</bdi></b>: {TX(c)}</li>' for a, b, c, k in items) + '</ol>'
    return f'<div class="nite n{len(items)}">' + ''.join(ST(n0 + i, f'<small>{a}</small><span class="ico">{b}</span><p>{TX(c)}</p>', cls='nc ' + k) for i, (a, b, c, k) in enumerate(items)) + '</div>'


def WIN(title, inner, sub='הדמיה', url=''):
    """A mock window of a web tool."""
    if MODE == 'pdf': return inner
    bar = f'<bdi class="wurl" dir="ltr">{url}</bdi>' if url else ''
    return f'<div class="wwin"><div class="wbar"><i></i><i></i><i></i><b>{title}</b>{bar}<small>{sub}</small></div><div class="wbody">{inner}</div></div>'


def PH2(title, bubbles):
    """A phone with messages. bubbles: (text, hour[, 'me'])."""
    if MODE == 'pdf':
        return '<div class="card">' + ''.join(f'<p><b><bdi>{b[1]}</bdi></b> {TX(b[0])}</p>' for b in bubbles) + '</div>'
    return f'<div class="phone"><div class="pht">{title}</div><div class="phs">' + ''.join(f'<div class="phm{" me" if len(b) > 2 else ""}">{TX(b[0])}<small>{b[1]}</small></div>' for b in bubbles) + '</div></div>'


KN = lambda e, t, sub='': f'<div class="knode"><em>{e}</em><b>{t}</b>' + (f'<small>{sub}</small>' if sub else '') + '</div>'
SUMX = lambda *p: '<div class="wlsum">' + ''.join(f'<i>{x}</i>' if isinstance(x, str) else f'<div class="{x[2]}"><b>{x[0]}</b><span>{x[1]}</span></div>' for x in p) + '</div>'
CODE = lambda t, cls='': f'<pre class="pcode {cls}" dir="ltr">{_html.escape(t)}</pre>'


def DB7(*sql, fk=True):
    """A fresh SQLite database after running the scripts."""
    c = _sq3.connect(':memory:', isolation_level=None)
    if fk: c.execute('PRAGMA foreign_keys = ON')
    for s in sql: c.executescript(s)
    return c


def ERRQ(c, sql):
    """The message of a statement that must fail."""
    try:
        c.executescript(sql)
    except _sq3.Error as e:
        return str(e)
    raise AssertionError('expected an error: ' + sql)


def RG(head, rows, k, hot=(), total=None, name='מה שחזר'):
    """The rows a query returned, in the tool, from step k on. hot: rows to mark in the last step (total)."""
    rows = [[str(x) for x in r] for r in rows]; al = list(range(len(rows)))
    e = {'hide': al, k: {'show': al}}
    if hot: e[total or k + 1] = {'show': al, 'cw': [[r, c] for r in hot for c in range(len(head))]}
    return [(name, head, rows, e, {'sub': 'תוצאת השאילתה'})]
