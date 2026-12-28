# Meeting 6: the pencil works in the body of the slides (Shay, 28.12.2026: not behind a slide, not behind a button).
# PEN puts marks on what is already written: highlighter, ring, underline, arrow, a handwritten note. HW (hand6.py) is handwriting in the layout, TN a cartoon.
exec(R('hand6.py'))
_TNS = {}
exec(R('toons6.py'), _TNS)
T6 = _TNS['T6']; T6['begin'] = T6['begin'][:2] + (T6['begin'][2].replace('עוד לא כלום.', 'עוד לא גמור.'),)
_MARKED = {}


def _find(sid):
    return next(s for s in SL if s['id'] == sid)


def PEN(sid, n, *cmds):
    """Marks on slide sid. n as in ST(n): together with that step when it exists, a click of its own when it does not; 0 = when the slide opens."""
    if MODE == 'pdf': return
    out = []
    for c in cmds:
        k = c[0]
        if k in ('hl', 'ring', 'und', 'x', 'box'): out.append([k, c[1], HCOL(c[2] if len(c) > 2 else ('y' if k == 'hl' else 'r'))])
        elif k == 'tick': out.append([k, c[1], HCOL('g')])
        elif k == 'arr': out.append([k, c[1], c[2], HCOL(c[3] if len(c) > 3 else 'r'), c[4] if len(c) > 4 else .2])
        elif k == 'hop': out.append([k, c[1], c[2], HCOL(c[3] if len(c) > 3 else 'r')])
        elif k == 'brace': out.append([k, c[1], c[2], c[3], HCOL(c[4] if len(c) > 4 else 'r')])
        elif k in ('note', 'at'):
            T, side, t = (c[1], c[2], c[3]) if k == 'note' else (c[1], c[2], c[3])
            s = c[4] if len(c) > 4 else 24; col = c[5] if len(c) > 5 else 'r'
            L = t.split('|'); wd = max(hand(x, s)[0] for x in L); P_ = []
            for i, x in enumerate(L):
                w0, ps = hand(x, s)
                P_ += [[d, f'translate({wd - w0 + dx:.1f} {i * s * 1.7 + dy:.1f}) rotate({rot:.1f} {cx:.1f} {s / 2:.1f}) scale({kk:.3f})', round(max(1.9, s * .125) / kk, 2)] for d, dx, dy, rot, kk, cx in ps]
            out.append([k, T, side, round(wd, 1), round(s * (1 + 1.7 * (len(L) - 1)), 1), HCOL(col), P_])
        else: raise AssertionError(k)
    j = _html.escape(json.dumps(out, ensure_ascii=False, separators=(',', ':')), quote=True)
    s = _find(sid)
    assert s['kind'] == 'slide', sid
    s['body'] += f'<i class="ink0" data-ink="{j}"></i>' if n == 0 else f'<i class="st inks" data-n="{round(n * 10)}" data-ink="{j}"></i>'
    _MARKED[sid] = _MARKED.get(sid, 0) + len(cmds)


def TN(key, w=300, cls=''):
    """A cartoon in the layout; the pencil draws it."""
    if MODE == 'pdf' or key not in T6: return ''
    W_, H_, inner = T6[key]
    return f'<svg class="pn t6 {cls}" dir="ltr" viewBox="0 0 {W_} {H_}" style="width:{w}px;height:{round(w * H_ / W_)}px" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>'


def SIDE(sid, key, n=0, w=300, cap=''):
    """A cartoon in a column of its own, beside what the slide already has."""
    if MODE == 'pdf' or key not in T6: return
    s = _find(sid)
    c = TN(key, w) + (f'<p class="t6c">{TX(cap)}</p>' if cap else '')
    s['body'] = f'<div class="sidet" style="--tw:{w}px"><div class="sidem">{s["body"]}</div>' + (ST(n, c, cls='sidec') if n else f'<div class="sidec">{c}</div>') + '</div>'


def OP(sid, key, w=420):
    """The drawing that opens a part, on a sheet of paper; the pencil draws it when the slide opens."""
    if MODE == 'pdf' or key not in T6: return
    s = _find(sid); assert s['kind'] == 'opener', sid
    s['h'] += f'</div><div class="opart">{TN(key, w)}</div><div>'
