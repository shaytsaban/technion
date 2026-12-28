# Meeting 6: original pencil cartoons. T6 = {key: (w, h, inner svg)}.
# class "s" = a stroke the pencil draws, class "f" = a fill (or a text) that fades in. DOM order = the order of the hand.
# Cast: Lidia (bun, apron, tablet; "dana" in the code), the program (a small computer with a face), the cook (tall hat, moustache), Olaf (blond beard, red scarf), Noa (curls, round glasses), Ron (hoodie, tired eyes).
import re as _re, html as _h

_I, _R, _G, _O, _B, _W = '#1b2d55', '#c4421f', '#0f9d90', '#e8960c', '#2f6fd6', '#ffffff'


def _s(d, c=_I, w=3): return f'<path class="s" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def _f(d, c, o=1): return f'<path class="f" d="{d}" fill="{c}"' + (f' opacity="{o}"' if o != 1 else '') + '/>'
def _fe(x, y, a, b, c): return f'<ellipse class="f" cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{c}"/>'
def _se(x, y, a, b, c=_I, w=3): return f'<ellipse class="s" cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def _e(x, y, a, b, c, s=_I, w=3): return _fe(x, y, a, b, c) + _se(x, y, a, b, s, w)
def _p(d, c, s=_I, w=3): return _f(d, c) + _s(d, s, w)
def _r(x, y, a, b, c, rx=6, s=_I, w=3):
    return (f'<rect class="f" x="{x}" y="{y}" width="{a}" height="{b}" rx="{rx}" fill="{c}"/>' +
            f'<rect class="s" x="{x}" y="{y}" width="{a}" height="{b}" rx="{rx}" fill="none" stroke="{s}" stroke-width="{w}"/>')


def _t(x, y, s, z=21, c=_I, rot=0):
    heb = _re.search('[א-ת]', s)
    return (f'<text class="f" x="{x}" y="{y}" text-anchor="middle" font-size="{z}" font-weight="800" fill="{c}" direction="{"rtl" if heb else "ltr"}"' +
            (f' transform="rotate({rot} {x} {y})"' if rot else '') + f'>{_h.escape(s)}</text>')


def _tag(x, y, s=1):
    """Lidia's name badge. x, y = its centre, s = scale: 54 x 28 units and a 17 unit word at s = 1."""
    a, b, w, h = x - 27 * s, y - 14 * s, 54 * s, 28 * s; q = 5 * s
    box = f'x="{a:.1f}" y="{b:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{q:.1f}"'
    return (f'<rect class="f" {box} fill="{_W}"/>' +
            _f(f'M{a:.1f} {b + 7 * s:.1f}L{a:.1f} {b + q:.1f}Q{a:.1f} {b:.1f} {a + q:.1f} {b:.1f}L{a + w - q:.1f} {b:.1f}Q{a + w:.1f} {b:.1f} {a + w:.1f} {b + q:.1f}L{a + w:.1f} {b + 7 * s:.1f}Z', '#f0705a') +
            f'<rect class="s" {box} fill="none" stroke="{_I}" stroke-width="2.6"/>' + _t(round(x, 1), round(y + 9.6 * s, 1), 'לידיה', round(17 * s, 1)))


def _bub(x, y, w, lines, tip, z=21, side='b', at=None):
    """A speech bubble: x, y = the top left corner, tip = where the tail points, side = the edge the tail leaves from (b, t)."""
    lines = [lines] if isinstance(lines, str) else lines
    h = len(lines) * (z + 6) + 14; at = at if at is not None else min(max(tip[0], x + 26), x + w - 26); r = 14
    if side == 'b':
        d = f'M{x + r} {y}L{x + w - r} {y}Q{x + w} {y} {x + w} {y + r}L{x + w} {y + h - r}Q{x + w} {y + h} {x + w - r} {y + h}L{at + 9} {y + h}L{tip[0]} {tip[1]}L{at - 9} {y + h}L{x + r} {y + h}Q{x} {y + h} {x} {y + h - r}L{x} {y + r}Q{x} {y} {x + r} {y}Z'
    else:
        d = f'M{x + r} {y}L{at - 9} {y}L{tip[0]} {tip[1]}L{at + 9} {y}L{x + w - r} {y}Q{x + w} {y} {x + w} {y + r}L{x + w} {y + h - r}Q{x + w} {y + h} {x + w - r} {y + h}L{x + r} {y + h}Q{x} {y + h} {x} {y + h - r}L{x} {y + r}Q{x} {y} {x + r} {y}Z'
    return _p(d, _W, _I, 2.6) + ''.join(_t(x + w / 2, y + 7 + (i + 1) * (z + 6) - 7, l, z) for i, l in enumerate(lines))


def _limb(d, c, w=17):
    """An arm, a leg, a neck: a tube with an outline."""
    a = f'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path class="f" d="{d}" {a} stroke="{_I}" stroke-width="{w + 5.4}"/><path class="f" d="{d}" {a} stroke="{c}" stroke-width="{w}"/>'


def _hand(x, y, c, r=9): return _e(x, y, r, r * .92, c, _I, 2.6)


class _L:
    """Local drawing space: origin, scale, mirror. Paths use absolute M L Q C Z only."""
    def __init__(s, x, y, k, m=False): s.x, s.y, s.k, s.m = x, y, k, -1 if m else 1
    def d(s, p):
        n = [0]
        def g(m):
            v = float(m.group(0)); n[0] += 1
            return f'{(s.x + s.m * v * s.k if n[0] % 2 else s.y + v * s.k):.1f}'
        return _re.sub(r'-?\d+(?:\.\d+)?', g, p)
    def p(s, d, c, w=3, o=_I): return _p(s.d(d), c, o, w)
    def f(s, d, c): return _f(s.d(d), c)
    def l(s, d, w=3, c=_I): return _s(s.d(d), c, w)
    def e(s, x, y, a, b, c, w=3, o=_I): return _e(s.x + s.m * x * s.k, s.y + y * s.k, a * s.k, b * s.k, c, o, w)
    def fe(s, x, y, a, b, c): return _fe(s.x + s.m * x * s.k, s.y + y * s.k, a * s.k, b * s.k, c)


SK = dict(dana='#f3cba4', cook='#eab893', olaf='#f9d3b6', noa='#d79c66', ron='#c58b5e', rabbi='#f0c6a2')
_BLOND, _DARK = '#f2c14e', '#3b2b28'
_HAT = 'M-34 -36L-37 -66C-66 -68 -66 -106 -36 -104C-30 -128 26 -130 32 -105C64 -108 66 -68 37 -66L34 -36Q0 -46 -34 -36Z'


def _eyes(L, k):
    if k in ('happy', 'closed'):
        u = -7 if k == 'happy' else 7
        return L.l(f'M-14 -8Q-6 {-8 + u} 2 -8', 3) + L.l(f'M14 -8Q21 {-8 + u} 28 -8', 3)
    r = {'wide': (11, 13.5), 'tired': (9.5, 9)}.get(k, (9, 11)); dx, dy = {'side': (-5, 1), 'up': (2, -5), 'down': (3, 5)}.get(k, (3.4, 1))
    if _MINI: o = L.fe(-6, -8, *r, _W) + L.fe(20, -8, *r, _W) + ''.join(_se(L.x + L.m * c * L.k, L.y - 8 * L.k, r[0] * L.k, r[1] * L.k, _I, 2.4) for c in (-6, 20)) + L.fe(-6 + dx, -8 + dy, 3.8, 4.2, _I) + L.fe(20 + dx, -8 + dy, 3.8, 4.2, _I)
    else: o = L.e(-6, -8, *r, _W, 2.4) + L.e(20, -8, *r, _W, 2.4) + L.fe(-6 + dx, -8 + dy, 3.8, 4.2, _I) + L.fe(20 + dx, -8 + dy, 3.8, 4.2, _I)
    if k == 'tired': o += L.l('M-17 -10L5 -10', 3) + L.l('M10 -10L31 -10', 3) + L.l('M-13 5Q-6 9 1 5', 2) + L.l('M14 5Q21 9 27 5', 2)
    return o


_BR = {'up': ('M-17 -25Q-7 -35 4 -28', 'M12 -28Q22 -36 31 -26'), 'flat': ('M-17 -23L4 -24', 'M12 -24L31 -23'), 'angry': ('M-18 -30L4 -21', 'M12 -21L32 -30'),
       'worry': ('M-18 -22Q-8 -29 3 -32', 'M13 -32Q23 -29 32 -22'), 'one': ('M-17 -23L4 -24', 'M12 -30Q22 -40 32 -29')}
_MO = {'smile': 'M-10 22Q6 36 22 20', 'flat': 'M-6 26L18 25', 'sad': 'M-8 31Q6 18 20 30', 'smirk': 'M-6 26Q12 30 22 18', 'wavy': 'M-10 27Q-4 20 2 27Q8 33 14 26Q18 21 23 26'}


def _mouth(L, k):
    if k in _MO: return L.l(_MO[k], 3)
    if k == 'grin': return L.p('M-12 19Q6 24 25 17Q22 40 5 39Q-10 38 -12 19Z', _W, 2.8) + L.l('M-10 27Q6 31 23 26', 1.8)
    if k == 'shout': return L.p('M-8 18Q8 12 23 17Q29 44 8 45Q-12 44 -8 18Z', '#7a1f1f', 2.8) + L.fe(8, 38, 9, 5, '#ef8f8f')
    if k == 'o': return L.e(8, 28, 6.5, 8, '#7a1f1f', 2.6)
    if k == 'whistle': return L.e(24, 25, 4.5, 4.5, '#7a1f1f', 2.6) + L.l('M14 20Q11 25 15 30', 2)
    return ''


_SLIM = False
_MINI = False
def _head(x, y, k, who, eyes='open', brow='up', mouth='smile', m=False, skin=None, hair=None):
    """Radius 50 in local units, looks to the right (m = mirrored)."""
    L = _L(x, y, k, m); sk = skin or SK.get(who, '#f0c6a2'); o = ''
    if who == 'dana':
        o += L.e(-24, -60, 20, 18, _DARK) + L.p('M-46 8C-62 -40 -30 -66 6 -58C40 -56 50 -30 44 -6L30 -20L-30 -14Z', _DARK)
    if who == 'noa' and _SLIM: o += L.p('M-36 34Q-62 32 -56 10Q-76 -4 -60 -22Q-70 -44 -46 -48Q-44 -70 -20 -66Q-4 -86 14 -72Q36 -80 42 -58Q62 -52 54 -32Q62 -16 46 -8L30 -20L-30 -10Z', '#7a4526', 2.8)
    elif who == 'noa':
        for a, b, r in [(-40, 14, 17), (-50, -8, 18), (-46, -32, 18), (-28, -50, 19), (0, -58, 20), (26, -48, 18), (42, -28, 15)]: o += L.e(a, b, r, r, '#7a4526', 2.6)
    if who == 'girl': o += L.p('M-44 44C-66 -40 -30 -64 4 -58C44 -56 54 -10 44 42L30 40L30 -10L-28 -10L-30 46Z', hair or '#a5502b')
    if who == 'olaf': o += L.p('M-46 6C-60 -42 -24 -64 6 -56C42 -58 54 -22 44 2Z', _BLOND)
    o += L.e(-42, 2, 9, 12, sk, 2.6) + L.e(0, 0, 43, 49, sk)                      # ear, face
    o += _eyes(L, eyes)
    if brow: o += L.l(_BR[brow][0], 3.6 if who != 'olaf' else 6, _I if who != 'olaf' else '#c98d12') + L.l(_BR[brow][1], 3.6 if who != 'olaf' else 6, _I if who != 'olaf' else '#c98d12')
    big = who in ('cook', 'olaf', 'rabbi', 'old')
    if who == 'olaf':
        o += L.p('M-46 6C-50 40 -44 86 -12 104C0 112 16 110 28 98C52 78 52 34 43 8C34 20 24 17 8 15C-10 14 -30 26 -46 6Z', _BLOND)
        o += L.l('M-26 52Q-22 76 -8 88', 2, '#c98d12') + L.l('M4 58Q6 80 10 94', 2, '#c98d12') + L.l('M28 50Q32 68 24 82', 2, '#c98d12')
        o += (L.p('M-10 27Q8 22 26 26Q24 44 8 44Q-8 44 -10 27Z', '#7a1f1f', 2.6) if mouth in ('grin', 'shout') else L.l('M-8 32Q8 42 24 30', 3))
    elif who == 'rabbi':
        o += L.p('M-42 8C-44 40 -34 78 2 92C34 80 46 40 42 8C32 18 20 16 6 16C-10 16 -28 22 -42 8Z', '#eef1f6') + L.l('M-8 32Q8 40 22 30', 3)
    else: o += _mouth(L, mouth)
    if who == 'cook': o += L.p('M10 14C-6 8 -24 14 -34 28C-18 32 0 30 10 22C20 30 36 30 48 24C40 12 24 8 10 14Z', '#4a3326')
    o += L.p('M8 -10C22 -14 44 -2 40 10C36 20 16 18 8 13' if big else 'M8 -8C18 -10 34 2 31 10C28 17 14 16 8 12', sk, 3)      # the nose
    if who == 'dana': o += L.p('M-42 -8C-40 -44 -8 -58 16 -48C34 -42 42 -26 42 -14C22 -18 6 -24 -4 -34C-12 -20 -26 -12 -42 -8Z', _DARK) + L.e(-42, 19, 4, 5, _O, 2)
    if who == 'noa': o += L.p('M-40 -14C-34 -42 -8 -52 10 -44C28 -44 38 -32 40 -18C22 -26 0 -34 -12 -28C-24 -28 -34 -22 -40 -14Z', '#7a4526', 2.6) + ''.join(f'<ellipse class="s" cx="{L.x + L.m * c * k:.1f}" cy="{L.y - 7 * k:.1f}" rx="{15.5 * k:.1f}" ry="{16.5 * k:.1f}" fill="none" stroke="{_R}" stroke-width="3.4"/>' for c in (-8, 23)) + L.l('M-24 -9L-41 -5', 3, _R)
    if who == 'ron': o += L.p('M-44 -8C-50 -34 -40 -52 -26 -54L-28 -66L-12 -57L-4 -70L6 -57L20 -66L22 -52C38 -46 44 -28 43 -14L32 -30L20 -24L8 -32L-6 -24L-18 -30L-30 -20Z', '#2c2a33')
    if who == 'olaf': o += L.p('M-44 -14C-40 -46 -12 -62 8 -56C30 -58 44 -36 44 -20C30 -34 14 -38 0 -36C-16 -36 -34 -28 -44 -14Z', _BLOND)
    if who == 'cook': o += L.p(_HAT, _W) + L.l('M-16 -48L-18 -70', 2) + L.l('M12 -49L14 -72', 2)
    if who == 'rabbi': o += L.p('M-62 -26Q0 -40 62 -26Q60 -18 0 -20Q-60 -18 -62 -26Z', _I) + L.p('M-36 -28L-32 -66Q0 -76 32 -66L36 -28Q0 -36 -36 -28Z', _I)
    if who == 'boy': o += L.p('M-44 -8C-50 -46 -14 -62 10 -54C34 -52 46 -32 43 -14C34 -26 26 -30 14 -30C-4 -22 -26 -24 -44 -8Z', hair or '#6b4a2f')
    if who == 'girl': o += L.p('M-42 -6C-40 -42 -10 -56 12 -48C32 -44 42 -28 42 -10C26 -14 14 -22 6 -32C-8 -18 -26 -10 -42 -6Z', hair or '#a5502b')
    if who == 'gran': o += L.e(2, -58, 17, 14, '#dfe3ea', 2.6) + L.p('M-44 -4C-50 -44 -14 -60 6 -52C34 -54 48 -28 43 -6C32 -28 14 -34 2 -30C-14 -34 -34 -22 -44 -4Z', '#dfe3ea') + ''.join(L.e(c, -7, 13, 11, 'none', 2.4) for c in (-6, 21))
    if who == 'old': o += L.p('M-44 0C-48 -18 -44 -30 -36 -36C-34 -22 -36 -8 -44 0Z', '#c9ced8', 2.6)
    return o


def _torso(x, y, w, h, c, apron=False, scarf=False):
    """Shoulders centred on x at height y, down to y + h."""
    a, b = w / 2, w / 2 * 1.18
    d = f'M{x - a * .5:.1f} {y}Q{x - a:.1f} {y + 2} {x - a * 1.02:.1f} {y + 22}L{x - b:.1f} {y + h}L{x + b:.1f} {y + h}L{x + a * 1.02:.1f} {y + 22}Q{x + a:.1f} {y + 2} {x + a * .5:.1f} {y}Z'
    o = _p(d, c)
    if apron: o += _p(f'M{x - a * .55:.1f} {y + 20}L{x + a * .55:.1f} {y + 20}L{x + b * .72:.1f} {y + h}L{x - b * .72:.1f} {y + h}Z', _W, _I, 2.4) + _s(f'M{x - a * .55:.1f} {y + 20}L{x - a * .3:.1f} {y + 2}M{x + a * .55:.1f} {y + 20}L{x + a * .3:.1f} {y + 2}', _I, 2.4)
    if scarf: o += _p(f'M{x - a * .8:.1f} {y - 6}Q{x} {y + 16} {x + a * .8:.1f} {y - 6}L{x + a * .8:.1f} {y + 12}Q{x} {y + 34} {x - a * .8:.1f} {y + 12}Z', '#d8432f')
    return o


def _belly(x, y, rx, ry, c): return _e(x, y, rx, ry, c)


def _pasta(x, y, k=1.0, plate=True, sad=False):
    """A plate of pasta."""
    L = _L(x, y, k); o = ''
    if plate: o += L.p('M-44 0Q0 22 44 0Q30 16 0 16Q-30 16 -44 0Z', '#e6ebf5', 2.8) + L.e(0, 0, 44, 9, _W, 2.8)
    o += L.p('M-27 -2C-30 -20 -14 -30 0 -28C16 -30 30 -18 27 -2Q0 8 -27 -2Z', '#ffd46b', 2.6, '#a86703')
    o += L.l('M-20 -6Q-12 -22 -2 -10Q6 0 14 -12Q20 -20 23 -8', 2.2, '#a86703') + L.l('M-14 -20Q-4 -12 4 -22Q12 -26 16 -17', 2.2, '#a86703')
    o += L.e(-2, -29, 7, 6, '#d8432f', 2.2)
    return o


def _tablet(x, y, w, h, rot=0):
    a = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"'
    return (f'<rect class="f" x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{_I}"{a}/><rect class="f" x="{x + 5}" y="{y + 5}" width="{w - 10}" height="{h - 10}" rx="3" fill="#dfeafd"{a}/>')


def _drops(*pts): return ''.join(_p(f'M{x} {y}Q{x + 7} {y + 10} {x} {y + 14}Q{x - 7} {y + 10} {x} {y}Z', '#8fd0f2', _B, 2) for x, y in pts)
def _lines(*q, c=_I, w=3): return ''.join(_s(f'M{a} {b}L{e} {f}', c, w) for a, b, e, f in q)


# the program: a friendly small computer. x = its centre, y = the top of the monitor, k = scale (the label keeps its size)
def _prog(x, y, k=1.0, eyes='open', mouth='smile', legs=24):
    L = _L(x, y, k); o = ''
    for m in (-1, 1): o += _limb(L.d(f'M{m * 20} 120L{m * 22} {120 + legs}'), '#8d98b3', 7 * k) + L.e(m * 27, 124 + legs, 14, 7, _I, 2)
    o += L.p('M-14 74L14 74L18 92L-18 92Z', '#aab4ca', 2.6) + _r(round(x - 45 * k, 1), round(y + 90 * k, 1), round(90 * k, 1), round(33 * k, 1), '#dfe6f5', 7) + _t(x, round(y + 107 * k + 6, 1), 'התוכנית', 20 if _MINI else 18 if k > .9 else 17, _I)
    o += _r(round(x - 54 * k, 1), y, round(108 * k, 1), round(78 * k, 1), '#c9d3ea', 12) + _r(round(x - 44 * k, 1), round(y + 9 * k, 1), round(88 * k, 1), round(59 * k, 1), '#e2f6f2', 7, _I, 2.4)
    dx, dy = {'open': (3, 1), 'up': (1, -5), 'side': (-5, 1)}.get(eyes, (0, 0))
    if eyes == 'happy': o += L.l('M-26 32Q-17 20 -8 32') + L.l('M8 32Q17 20 26 32')
    else: o += L.e(-17, 29, 9, 11, _W, 2.4) + L.e(17, 29, 9, 11, _W, 2.4) + L.fe(-17 + dx, 29 + dy, 4, 4.6, _I) + L.fe(17 + dx, 29 + dy, 4, 4.6, _I)
    o += L.fe(-32, 45, 6, 4, '#f7b7a5') + L.fe(32, 45, 6, 4, '#f7b7a5')
    if mouth == 'grin': o += L.p('M-15 45Q0 49 15 45Q12 63 0 63Q-12 63 -15 45Z', '#7a1f1f', 2.6)
    elif mouth == 'o': o += L.e(0, 53, 5, 5.5, '#7a1f1f', 2.4)
    else: o += L.l('M-12 48Q0 59 12 48')
    return o


def _slip(x, y): return _p(f'M{x - 12} {y}L{x - 12} {y - 36}L{x + 12} {y - 36}L{x + 12} {y}Z', '#fffdf2', _I, 2.4) + _s(f'M{x - 6} {y - 27}L{x + 6} {y - 27}M{x - 6} {y - 18}L{x + 6} {y - 18}M{x - 6} {y - 9}L{x + 3} {y - 9}', '#5d6a86', 2.2)
def _salad(x, y, k=.5):
    L = _L(x, y, k); return L.p('M-36 -4Q-40 -26 -20 -24Q-12 -44 4 -30Q22 -42 26 -22Q42 -20 36 -4Z', '#5fbf6a', 2.4, '#1c6b34') + L.e(8, -18, 7, 7, '#e0443a', 2) + L.p('M-42 -4L42 -4Q34 30 0 30Q-34 30 -42 -4Z', '#bfe6df', 2.4)
def _tray(x, y, w=112):
    """The whole order on one tray: slip, pasta, salad. y = the top of the tray."""
    return _slip(x - 38, y) + _pasta(x - 3, y - 9, .46) + _salad(x + 36, y - 15, .46) + _p(f'M{x - w / 2} {y}L{x + w / 2} {y}L{x + w / 2 - 8} {y + 9}L{x - w / 2 + 8} {y + 9}Z', '#d9a066', _I, 2.6)
def _g(rot, x, y, inner): return f'<g transform="rotate({rot} {x} {y})">{inner}</g>'


T6 = {}
_floor = lambda w, y: _s(f'M8 {y}Q{w / 2:.0f} {y + 4} {w - 8} {y}', '#9aa5bd', 2.6)


def _fork(x, y, k=1.0):
    L = _L(x, y, k); return L.l('M0 40L0 6', 4.4, '#6b7690') + L.l('M-7 -12L-7 0Q0 10 7 0L7 -12M0 -12L0 2', 2.8, '#6b7690')


# 1. a third of a meal
def _third():
    o = ''
    for x, y, wh, hr, c, ey, sk in [(60, 150, 'boy', '#6b4a2f', '#7fc8bd', 'wide', '#f0c6a2'), (143, 132, 'girl', '#a5502b', '#f3a88f', 'wide', '#e5b088'), (214, 152, 'old', None, '#9db8e8', 'wide', '#c99468')]:
        o += _torso(x, y + 30, 62, 70, c) + _head(x, y, .62, wh, ey, 'worry', 'o' if x != 143 else 'sad', skin=sk, hair=hr)
    for x, y, c, sk in [(24, 176, '#7fc8bd', '#f0c6a2'), (108, 164, '#f3a88f', '#e5b088'), (180, 176, '#9db8e8', '#c99468')]:
        o += _limb(f'M{x + 8} 222Q{x - 6} 200 {x} {y}', c, 12) + _fork(x, y - 26, .9) + _hand(x, y, sk, 8)
    o += _p('M6 226L270 226L284 262L-2 262Z', '#fbe9d8') + _s('M20 262L20 312M256 262L256 312', _I, 4) + _s('M30 244L52 244M120 244L142 244M210 244L232 244', '#e0b48f', 3)
    o += _torso(352, 170, 84, 144, '#ffffff', True) + _head(350, 126, .84, 'cook', 'closed', 'up', '', True)
    o += _limb('M322 196Q304 228 296 200', '#ffffff', 16) + _hand(294, 194, SK['cook'], 10) + _pasta(288, 174, .74)
    o += _limb('M392 196Q412 226 386 238', '#ffffff', 16) + _hand(382, 238, SK['cook'], 10)
    o += _bub(18, 8, 236, 'מי הזמין שליש ארוחה?', (312, 140), 21, 'b', 232)
    return o
T6['third'] = (430, 318, _third())


# 2. BEGIN: the kitchen sees nothing
def _begin():
    o = _r(318, 104, 112, 126, '#e3e9f6', 4) + _r(330, 116, 88, 98, '#fff4dc', 3) + _r(308, 226, 124, 14, '#c9d3ea', 3) + _t(374, 262, 'המטבח', 19, '#5d6a86')
    o += _limb('M376 214C392 150 356 104 318 118C286 132 262 142 236 130', SK['cook'], 24)
    for a, b, c, d in [(352, 118, 346, 140), (310, 112, 316, 136), (280, 126, 284, 148)]: o += _s(f'M{a} {b}Q{(a + c) / 2 + 4} {(b + d) / 2} {c} {d}', '#b9825c', 2.2)
    o += _head(220, 126, .72, 'cook', 'wide', 'one', '', True)
    o += _torso(82, 186, 88, 126, '#2f8f86', True) + _head(84, 142, .92, 'dana', 'side', 'one', 'smirk', True)
    o += _tablet(52, 235, 62, 70, -8) + _limb('M40 224Q16 274 66 284', '#2f8f86', 16) + _limb('M126 224Q146 270 98 268', '#2f8f86', 16) + _hand(70, 284, SK['dana'], 10) + _hand(95, 268, SK['dana'], 10) + _tag(83, 211, 1.05)
    o += _bub(268, 14, 132, 'מה כתבת?', (246, 142), 21, 'b', 292)
    o += _bub(14, 14, 156, 'עוד לא כלום.', (74, 78), 21, 'b', 84)
    return o
T6['begin'] = (440, 316, _begin())


# 3. COMMIT: everything together
def _commit():
    o = _floor(440, 306)
    # the kitchen window: the shutter is up
    o += _r(306, 58, 130, 176, '#fff4dc', 4) + _r(306, 58, 130, 34, '#aab4ca', 4) + _s('M308 69L434 69M308 80L434 80', '#5d6a86', 2.4) + _s('M371 92L371 101', _I, 3) + _t(371, 266, 'המטבח', 19, '#5d6a86')
    o += _torso(388, 206, 60, 26, '#ffffff') + _head(388, 180, .58, 'cook', 'happy', 'up', '', True) + _r(296, 230, 146, 14, '#c9d3ea', 3)
    # the program and the stamp
    o += _prog(66, 92, 1.0, 'open', 'grin', 78)
    o += _p('M126 268L252 268L252 282L126 282Z', '#e9c9a0') + _s('M142 282L142 306M236 282L236 306', _I, 4)
    o += _p('M144 218L230 218L238 266L136 266Z', '#d8432f') + _t(187, 250, 'COMMIT', 20, '#ffffff') + _p('M173 218L177 184L197 184L201 218Z', '#a86703') + _e(187, 174, 21, 17, '#c98d12')
    o += _limb('M112 196Q150 214 172 178', '#8d98b3', 9) + _hand(174, 174, '#dfe6f5', 9) + _limb('M112 188Q146 132 184 160', '#8d98b3', 9) + _hand(186, 160, '#dfe6f5', 9)
    o += _lines((126, 250, 112, 240), (128, 236, 118, 222), (246, 254, 262, 246), (244, 240, 258, 226), c=_R, w=4)
    # one tray, one piece
    o += _g(-6, 268, 160, _tray(268, 160)) + _limb('M366 218Q346 214 330 172', '#ffffff', 12) + _hand(328, 166, SK['cook'], 8)
    o += _lines((196, 128, 214, 126), (190, 142, 212, 140), c=_B, w=3.4)
    return o + _bub(6, 8, 188, 'הכול, במכה אחת!', (66, 90), 21, 'b', 66)
T6['commit'] = (446, 318, _commit())


# 4. ROLLBACK: a film in reverse
def _rollback():
    o = _floor(458, 306)
    # the wall between them: a closed shutter
    o += _r(168, 56, 74, 250, '#b9c1d2', 4) + _s(''.join(f'M170 {y}L240 {y}' for y in range(72, 304, 16)), '#6b7690', 2.4)
    o += _s('M184 138L205 118L226 138', _I, 2.6) + _r(176, 138, 58, 34, _W, 5) + _t(205, 162, 'סגור', 20, _R)
    # the kitchen: nothing happened there
    o += _s('M6 12L66 12', _I, 4) + _p('M12 14L60 14L60 58L54 53L48 58L42 53L36 58L30 53L24 58L18 53L12 58Z', '#fffdf2', _I, 2.4) + _t(36, 41, '1216', 18)
    o += _torso(104, 206, 80, 100, '#ffffff', True) + _head(102, 164, .76, 'cook', 'happy', 'up', '', True)
    o += _s('M62 268L104 250', _I, 9) + _e(46, 264, 28, 28, '#8d98b3') + _se(46, 264, 19, 19, '#c9d3ea', 3)
    o += _limb('M136 230Q146 268 108 252', '#ffffff', 14) + _hand(103, 250, SK['cook'], 9) + _limb('M72 228Q48 232 50 252', '#ffffff', 14) + _p('M34 254Q48 244 64 256L62 272Q48 264 36 272Z', '#ffd46b', _I, 2.4) + _hand(50, 254, SK['cook'], 9)
    for x, y in [(36, 164), (20, 128)]: o += _fe(x, y, 5, 4, _I) + _s(f'M{x + 5} {y}L{x + 5} {y - 18}Q{x + 12} {y - 14} {x + 13} {y - 8}', _I, 2.6)
    # the other side: the whole tray goes to the bin
    o += _prog(304, 108, .92, 'side', 'o', 66)
    o += _p('M342 232L458 232L452 306L348 306Z', '#ffe3dc', _R) + _r(340, 222, 118, 13, _R, 5, _I, 2.6) + _t(400, 277, 'ROLLBACK', 17, _R)
    o += _g(38, 388, 128, _p('M334 128L442 128L434 137L342 137Z', '#d9a066', _I, 2.6))
    o += _g(18, 382, 190, _slip(382, 204)) + _g(-24, 410, 200, _pasta(408, 208, .46)) + _g(20, 436, 180, _salad(436, 182, .46)) + _s('M424 166L448 190M448 166L424 190', '#e0263c', 5)
    o += _limb('M344 204Q366 172 352 106', '#8d98b3', 9) + _hand(350, 102, '#dfe6f5', 9) + _limb('M264 204Q240 190 292 164', '#8d98b3', 9) + _hand(296, 170, '#dfe6f5', 8) + _limb('M299 166L303 152', '#dfe6f5', 6)
    o += _bub(74, 6, 124, 'שקט הערב.', (112, 72), 21, 'b', 122) + _bub(270, 6, 146, 'לא קרה כלום.', (304, 104), 20, 'b', 306)
    return o
T6['rollback'] = (460, 316, _rollback())


# 5. ROLLBACK after COMMIT
def _mailbox():
    o = _floor(410, 306)
    o += _p('M34 304L34 92Q34 48 96 48Q158 48 158 92L158 304Z', '#d8432f') + _r(48, 104, 96, 20, '#5e130a', 8) + _r(50, 142, 92, 34, _W, 5) + _t(96, 166, 'COMMIT', 20, _R)
    o += _p('M26 304L166 304L166 290L26 290Z', '#a53321') + _p('M56 214L136 214L136 262L56 262Z', '#fff0ea', _I, 2.6) + _p('M66 226L126 226L126 256L66 256Z', '#fffdf2', _I, 2.4) + _s('M66 226L96 244L126 226', _I, 2.4)
    o += _s('M88 206L88 200M104 206L104 198', '#ffd0c4', 3)
    o += _limb('M262 222Q250 268 190 262', '#3b4f7d', 19) + _limb('M282 232Q292 280 262 300', '#3b4f7d', 19)
    o += _p('M186 246Q170 250 172 276L186 276L190 262Z', _DARK, _I, 2.6) + _p('M250 292L292 296L290 308L244 308Z', _DARK, _I, 2.6)
    o += _p('M200 158C222 140 276 146 294 176C306 204 300 236 284 244L240 236C214 214 200 190 200 158Z', '#e8960c')
    o += _limb('M206 172Q166 152 140 116', '#e8960c', 20) + _s('M120 120Q134 128 150 114', '#5e130a', 6)
    o += _head(236, 118, .92, 'old', 'closed', 'angry', 'shout', True, skin='#efc09a')
    o += _limb('M284 184Q316 196 304 166', '#e8960c', 17) + _hand(302, 162, '#efc09a', 11)
    o += _drops((288, 78), (304, 98), (272, 60)) + _lines((172, 84, 160, 74), (180, 72, 172, 58), c=_R, w=3.6)
    o += _bub(262, 8, 140, 'ROLLBACK!', (258, 132), 22, 'b', 326)
    return o
T6['mailbox'] = (412, 316, _mailbox())


# 6. one of them, not both
def _door(x, w, c, dark, light, word):
    o = _r(x, 72, w, 234, light, 4, dark) + _r(x + 9, 122, w - 18, 184, c, 3) + _s(f'M{x + 22} 136L{x + w - 22} 136L{x + w - 22} 202L{x + 22} 202ZM{x + 22} 218L{x + w - 22} 218L{x + w - 22} 292L{x + 22} 292Z', dark, 2.6)
    return o + _r(x + 3, 80, w - 6, 34, _W, 6, dark) + _t(x + w / 2, 104, word, 19, dark)
def _huppa():
    """One of the two doors. The key kept its first name."""
    o = _floor(448, 306)
    o += _door(8, 116, '#7fd0a0', '#1c8a4c', '#dff5e6', 'COMMIT') + _e(108, 214, 5, 5, '#ffd46b', _I, 2.2) + _door(326, 122, '#f08b78', _R, '#ffe3dc', 'ROLLBACK') + _e(342, 214, 5, 5, '#ffd46b', _I, 2.2)
    o += _torso(225, 168, 132, 138, '#2b3a5e') + _p('M208 168L225 196L242 168Z', _W, _I, 2.4) + _p('M225 184L212 177L212 191ZM225 184L238 177L238 191Z', _R, _I, 2.2)
    o += _head(223, 124, .84, 'boy', 'open', 'up', 'smile', skin='#b57f55', hair='#2c2a33') + _p('M182 104Q178 74 224 70Q270 74 264 104Q224 92 182 104Z', '#2b3a5e') + _p('M182 104Q224 90 264 104L268 113Q224 98 180 113Z', _O)
    o += _limb('M168 194Q146 238 204 230L262 212', '#3a4c78', 19) + _hand(268, 210, '#b57f55', 10) + _limb('M282 194Q304 240 246 234L186 214', '#3a4c78', 19) + _hand(180, 211, '#b57f55', 10)
    o += _prog(172, 252, .82, 'up', 'smile', 6) + _limb('M212 338Q230 350 242 330', '#8d98b3', 8)
    o += _tray(268, 318, 108) + _hand(244, 330, '#dfe6f5', 8)
    return o + _bub(118, 6, 214, 'דלת אחת. לא שתיהן.', (225, 68), 21, 'b', 225)
T6['huppa'] = (456, 368, _huppa())


# 7. half an order
def _lonely():
    o = _f('M176 6L224 6L330 262L70 262Z', '#fff0b8', .75)
    o += _p('M4 262L396 262L380 302L20 302Z', '#d9a066') + _s('M70 282L330 282', '#a86703', 2.4)
    for m in (0, 1):
        g = lambda x: 400 - x if m else x
        o += _p(f'M{g(4)} 8L{g(84)} 8Q{g(78)} 120 {g(34)} 170Q{g(52)} 220 {g(48)} 264L{g(4)} 264Z', '#c43a2a') + _s(f'M{g(28)} 12Q{g(30)} 100 {g(16)} 160M{g(56)} 12Q{g(54)} 90 {g(30)} 150M{g(30)} 184L{g(28)} 258', '#7e1f13', 2.6) + _s(f'M{g(8)} 170L{g(38)} 170', _O, 6)
    o += _r(176, 4, 48, 16, _I, 4)
    L = _L(200, 238, 1.5)
    o += _pasta(200, 238, 1.5)
    o += L.e(-9, -13, 5.4, 6.4, _W, 2.4) + L.e(9, -13, 5.4, 6.4, _W, 2.4) + L.fe(-9, -11, 2.4, 2.8, _I) + L.fe(9, -11, 2.4, 2.8, _I) + L.l('M-16 -22L-6 -25M16 -22L6 -25', 3) + L.l('M-6 0Q0 -5 6 0', 3)
    o += _drops((222, 222))
    o += _s('M136 240L122 214M264 240L278 214', _I, 4) + _hand(121, 210, '#ffd46b', 7) + _hand(279, 210, '#ffd46b', 7)
    o += _bub(236, 84, 128, 'איפה כולם?', (222, 178), 21, 'b', 262)
    return o
T6['lonely'] = (400, 308, _lonely())


# 8. the critical path
def _case(x, y, w, h, c): return _s(f'M{x + w * .32:.0f} {y}L{x + w * .32:.0f} {y - 12}L{x + w * .68:.0f} {y - 12}L{x + w * .68:.0f} {y}', _I, 4) + _r(x, y, w, h, c, 7) + _s(f'M{x + w * .22:.0f} {y + 3}L{x + w * .22:.0f} {y + h - 3}M{x + w * .78:.0f} {y + 3}L{x + w * .78:.0f} {y + h - 3}', _I, 2.4)
def _keys():
    o = _floor(440, 304) + _r(8, 78, 84, 226, '#cfe3f7', 4) + _r(18, 88, 64, 216, '#8fc1ea', 3) + _e(74, 200, 4, 4, _O, _I, 2)
    o += _torso(132, 172, 66, 132, '#6d4df2') + _head(132, 126, .74, 'girl', 'tired', 'angry', 'flat', skin='#e5b088', hair='#3b2b28')
    o += _limb('M106 196Q92 224 116 226', '#6d4df2', 14) + _hand(120, 226, '#e5b088', 9) + _limb('M160 196Q180 206 164 222', '#6d4df2', 14) + _hand(160, 224, '#e5b088', 9) + _e(148, 214, 7, 7, _W, _I, 2.2)
    o += _torso(206, 232, 46, 72, '#f3a88f') + _head(206, 202, .54, 'boy', 'closed', 'flat', 'flat', skin='#e5b088') + _t(236, 170, 'z', 22, '#5d6a86') + _t(250, 152, 'z', 26, '#5d6a86')
    o += _case(76, 252, 50, 52, _O) + _case(140, 262, 42, 42, _G) + _p('M228 268L252 268L250 304L230 304Z', '#ef8f9c')
    o += _p('M282 304L282 214Q282 196 300 196L412 196Q430 196 430 214L430 304Z', '#7fa7dd') + _r(296, 240, 120, 40, '#a9c5ec', 8) + _r(272, 226, 26, 78, '#6f97cf', 10) + _r(414, 226, 24, 78, '#6f97cf', 10)
    o += _p('M318 252C312 206 340 178 370 184C400 188 408 222 400 252Z', '#31415f') + _s('M358 186Q352 206 362 226', _W, 2.4)
    o += _limb('M334 212Q300 176 318 138', '#31415f', 18) + _limb('M388 210Q412 180 398 140', '#31415f', 18) + _p('M302 140Q300 122 322 120L336 128L332 142Z', _DARK, _I, 2.6) + _p('M386 142L384 128L402 118Q420 124 416 142Z', _DARK, _I, 2.6)
    o += f'<g transform="rotate(-18 360 104)">' + _r(334, 86, 50, 34, '#a9c5ec', 8) + '</g>' + _lines((300, 180, 288, 172), (416, 188, 428, 180), (420, 204, 434, 202), c=_R, w=3.4)
    o += _s('M352 294L364 294M364 294L364 300M358 294L358 299', _O, 3.4) + _se(346, 294, 6, 6, _O, 3.4)
    o += _bub(68, 8, 290, 'כולנו מוכנים, חוץ מאבא', (148, 82), 21, 'b', 168)
    return o
T6['keys'] = (444, 312, _keys())


# 9. ninety percent
def _ninety():
    o = _floor(430, 312) + _s('M6 6L92 88M6 6L6 96M6 6L104 6M6 40Q22 34 40 6M6 66Q40 56 66 6M6 90Q62 78 92 6', '#9aa5bd', 2.2)
    o += _s('M66 48L66 92', '#9aa5bd', 2) + _e(66, 100, 8, 9, _I) + _s('M58 98L48 90M58 102L46 104M60 106L50 116M74 98L84 90M74 102L86 104M72 106L82 116', _I, 2.2) + _fe(63, 98, 2, 2, _W) + _fe(69, 98, 2, 2, _W)
    o += _r(84, 176, 12, 112, '#c98d4a', 5) + _r(84, 270, 96, 12, '#c98d4a', 5) + _s('M92 282L88 310M172 282L176 310', _I, 4) + _limb('M150 264L206 264L208 300', '#3b4f7d', 20) + _p('M196 298L222 298Q236 300 234 311L196 311Z', _DARK, _I, 2.6) + _torso(146, 172, 84, 98, '#5d7fa8') + _p('M108 180Q100 118 150 112Q200 118 194 180Q150 200 108 180Z', '#4c6d95') + _head(152, 138, .82, 'ron', 'tired', 'flat', '')
    o += _limb('M184 200Q212 224 244 221', '#5d7fa8', 17) + _hand(250, 220, SK['ron'], 10)
    o += _p('M122 146C116 178 130 200 124 226C118 252 134 270 128 292C124 304 110 304 98 300C104 316 140 318 154 306C168 294 154 274 162 254C172 230 166 206 178 184C184 168 184 156 184 144C176 160 166 158 154 158C142 160 128 158 122 146Z', '#8a5a3a')
    o += _s('M136 172Q148 206 138 236Q134 262 142 292M154 174Q158 206 152 236Q144 264 150 286M170 168Q164 196 158 222', '#5a3722', 2.2) + _s('M144 170Q156 177 168 168', '#f6d9c0', 3.6)
    o += _r(196, 228, 226, 14, '#e9c9a0', 3) + _s('M214 242L214 308M406 242L406 308', _I, 4)
    o += _r(268, 116, 142, 96, _I, 8) + _r(277, 125, 124, 78, '#e8f1ff', 4) + _t(339, 164, '90%', 34, _B) + _r(289, 176, 100, 14, _W, 6, _I, 2.2) + f'<rect class="f" x="291" y="178" width="88" height="10" rx="4" fill="{_G}"/>' + _p('M326 212L352 212L358 228L320 228Z', '#c9d3ea')
    o += _s('M410 116Q424 128 410 148M410 116L428 108M410 130L426 134', '#9aa5bd', 2)
    o += _bub(196, 30, 146, 'כמעט גמור', (196, 140), 22, 'b', 226)
    return o
T6['ninety'] = (430, 320, _ninety())


# 10. scope creep
def _creep():
    o = _floor(420, 312)
    for x, y, w, h, c, r in [(150, 206, 110, 44, '#f6c56b', 2), (166, 164, 92, 42, '#9db8e8', -4), (146, 122, 96, 42, '#f3a88f', 5), (164, 82, 78, 40, '#a5dccf', -7)]:
        o += f'<g transform="rotate({r} {x + w / 2} {y + h / 2})">' + _r(x, y, w, h, c, 4) + _s(f'M{x + w / 2} {y}L{x + w / 2} {y + h}', _I, 2) + '</g>'
    o += _limb('M118 300Q112 284 128 268', '#3b4f7d', 18) + _limb('M196 300Q214 286 194 266', '#3b4f7d', 18)
    o += _p('M108 304L140 304L140 294Q122 288 108 304ZM182 304L214 304Q206 288 182 294Z', _DARK, _I, 2.6)
    o += _p('M112 276Q104 226 142 220Q180 218 196 276Q152 292 112 276Z', '#5d7fa8')
    o += _limb('M124 238Q104 262 140 254', '#5d7fa8', 15) + _head(100, 226, .7, 'ron', 'wide', 'worry', 'wavy') + _hand(152, 252, SK['ron'], 10) + _limb('M182 244Q226 276 240 256', '#5d7fa8', 15) + _hand(242, 252, SK['ron'], 10)
    o += _drops((64, 186), (50, 206), (134, 178)) + _s('M138 96Q128 104 132 116M262 92Q272 102 266 116M136 150Q126 158 132 172M268 160Q278 168 270 182', _R, 3)
    o += _r(300, 262, 92, 10, '#d9a066', 3) + _s('M312 272L304 308M380 272L388 308M308 292L384 292', _I, 4)
    o += _limb('M334 222L334 250', '#3b4f7d', 17) + _limb('M364 222L364 250', '#3b4f7d', 17) + _p('M320 262L344 262L342 248L328 250ZM350 262L374 262L372 248L358 250Z', _DARK, _I, 2.6)
    o += _belly(350, 184, 52, 50, '#2f8f86') + _p('M366 132Q388 128 396 142Q404 156 418 148L414 168Q396 172 386 160Q378 150 362 152Z', '#d8432f') + _s('M412 152L409 165', _W, 2.4) + _head(346, 104, .72, 'olaf', 'happy', 'up', 'grin', True)
    o += _limb('M314 168Q270 130 236 74', '#2f8f86', 16) + _hand(233, 68, SK['olaf'], 10) + _e(212, 64, 9, 9, '#e0263c', _I, 2.6) + _s('M213 55Q216 44 226 42', '#1c8a4c', 3)
    o += _bub(246, 4, 168, 'רק עוד דבר קטן', (318, 78), 21, 'b', 304)
    return o
T6['creep'] = (422, 318, _creep())


# 11. a double click
def _press():
    o = _floor(430, 310)
    for i in range(7): o += _pasta(352 + (-1) ** i * (4 + i % 3 * 3), 290 - i * 33, .92)
    o += _lines((300, 70, 312, 82), (404, 66, 394, 80), (352, 50, 352, 40), c=_R, w=3.6)
    o += _torso(92, 196, 92, 114, '#f3a88f') + _head(96, 146, .94, 'boy', 'wide', 'angry', 'grin', skin='#eab893', hair='#a5502b')
    o += f'<g transform="rotate(8 216 226)">' + _r(182, 174, 70, 118, _I, 10) + _r(189, 184, 56, 96, '#e8f1ff', 4) + _r(194, 222, 46, 42, _G, 8) + _t(217, 257, 'שלח', 18, _W) + _s('M197 196L236 196M197 208L226 208', '#9db8e8', 4) + '</g>'
    o += _limb('M60 226Q96 306 190 284', '#f3a88f', 17) + _hand(196, 282, '#eab893', 11)
    for d in ('M126 218Q166 150 204 214', 'M126 218Q160 122 192 176'): o += _s(d, '#e8b7a5', 3)
    o += _limb('M126 220Q166 168 196 210', '#f3a88f', 17) + _hand(198, 212, '#eab893', 11) + _limb('M205 218L213 228', '#eab893', 7)
    o += _lines((240, 214, 256, 206), (244, 228, 262, 228), (182, 246, 170, 256), c=_R, w=4) + _drops((44, 96))
    o += _bub(14, 6, 292, 'לחצתי פעם אחת. אולי שבע.', (120, 88), 21, 'b', 134)
    return o
T6['press'] = (430, 318, _press())


# 12. more cooks, the same egg
def _egg():
    o = ''
    for x, y, k, m, e, b, sk in [(140, 158, .6, False, 'down', 'worry', '#c99468'), (308, 158, .6, True, 'down', 'worry', '#f3cba4')]:
        o += _torso(x, y + 26, 60, 80, '#ffffff') + _head(x, y, k, 'cook', e, b, '', m, skin=sk)
    o += _torso(224, 158, 64, 90, '#ffffff') + _head(224, 132, .62, 'cook', 'down', 'one', '', skin='#eab893')
    o += _r(150, 214, 148, 80, '#8d98b3', 10) + _p('M142 214L306 214L306 200L142 200Z', '#aab4ca') + _e(224, 200, 80, 14, '#cfe8f7') + _e(224, 194, 15, 19, '#fffaf0') + _se(196, 202, 5, 3, _B, 2) + _se(256, 203, 6, 3, _B, 2)
    o += _s('M150 236Q124 236 126 250Q130 262 150 256M298 236Q324 236 322 250Q318 262 298 256', _I, 5)
    o += _p('M196 296Q192 306 200 310Q206 304 210 312Q218 302 224 312Q232 302 238 312Q244 304 250 310Q258 304 252 296Z', _O, _R, 2.4)
    for x, y, k, m, sk in [(58, 196, .7, False, '#eab893'), (390, 196, .7, True, '#b57f55')]:
        o += _torso(x, y + 34, 74, 84, '#ffffff', True) + _head(x, y, k, 'cook', 'wide', 'up', '', m, skin=sk)
    o += _limb('M86 250Q114 274 132 262', '#ffffff', 15) + _hand(136, 258, '#eab893', 9)
    o += _limb('M360 252Q336 262 330 232', '#ffffff', 15) + _e(328, 214, 18, 18, _W) + _r(323, 188, 10, 8, _O, 2, _I, 2.4) + _s('M328 214L328 202M328 214L337 219', _R, 3) + _hand(332, 236, '#b57f55', 9)
    o += _bub(60, 2, 328, 'חמישה טבחים, ועדיין שבע דקות', (356, 176), 21, 'b', 350)
    return o
T6['egg'] = (448, 318, _egg())


# 13. go or no go
def _rocket():
    o = _floor(430, 308)
    o += _p('M84 254Q70 284 92 304Q100 290 112 306Q124 290 136 306Q148 290 158 304Q178 284 166 254Z', _O, _R, 3) + _p('M104 254Q98 276 112 288Q124 276 136 288Q150 274 146 254Z', '#ffe08a', _O, 2.4)
    o += _p('M66 190L30 250L68 238ZM184 190L220 250L182 238Z', _R) + _r(62, 162, 126, 92, '#aab4ca', 14) + _r(54, 154, 142, 16, '#8d98b3', 6) + _e(125, 212, 22, 22, '#dfeafd') + _s('M113 214L122 223L138 204', _G, 4.5)
    o += _belly(125, 136, 48, 34, '#2f8f86') + _head(122, 76, .7, 'olaf', 'wide', 'worry', '', False)
    o += _p('M84 48Q86 6 122 6Q160 6 160 48L168 48L168 56L76 56L76 48Z', '#c9d3ea') + _s('M168 50L200 44', _I, 8) + _p('M80 124Q50 118 30 132L36 144Q56 132 82 140Z', '#d8432f')
    o += _limb('M84 132Q58 150 66 166', '#2f8f86', 15) + _hand(68, 168, SK['olaf'], 9) + _limb('M166 132Q194 148 184 164', '#2f8f86', 15) + _hand(182, 167, SK['olaf'], 9) + _drops((172, 78), (184, 96))
    o += _torso(350, 196, 80, 112, '#e8960c') + _head(350, 142, .84, 'noa', 'open', 'one', 'flat', True)
    o += _r(248, 262, 56, 44, '#c9d3ea', 6) + _s('M276 262L262 216', _I, 6) + _e(261, 210, 11, 11, _R)
    o += _limb('M314 220Q288 244 272 220', '#e8960c', 15) + _hand(270, 214, SK['noa'], 9)
    o += _r(358, 226, 52, 66, '#fffdf2', 4) + _s('M366 240L371 245L379 235M366 256L371 261L379 251', _G, 3.4) + _s('M385 241L402 241M385 257L402 257M385 274L402 274', '#5d6a86', 3) + _t(372, 281, '?', 18, _R) + _limb('M388 220Q420 246 408 262', '#e8960c', 15) + _hand(406, 264, SK['noa'], 9)
    o += _bub(212, 8, 156, 'עולים או לא?', (324, 96), 21, 'b', 306)
    return o
T6['rocket'] = (430, 314, _rocket())


# 14. the buffer
def _umbrella():
    o = _floor(440, 306) + _e(386, 60, 26, 26, '#ffd46b', _O) + ''.join(_s(d, _O, 4) for d in ('M386 24L386 14', 'M422 60L432 60', 'M412 34L419 27', 'M360 34L353 27', 'M350 60L340 60', 'M412 86L419 93', 'M360 86L353 93', 'M386 96L386 106'))
    for x, y, wh, c, sk, hr in [(236, 176, 'boy', '#7fc8bd', '#eab893', '#6b4a2f'), (306, 184, 'girl', '#f3a88f', '#f3cba4', '#a5502b')]:
        o += _torso(x, y + 36, 60, 94 if x == 236 else 86, c) + _head(x, y, .64, wh, 'happy', 'up', 'grin', True, skin=sk, hair=hr)
    o += _limb('M212 226Q190 238 186 214', '#7fc8bd', 12) + _hand(186, 208, '#eab893', 8) + _limb('M180 206L172 200', '#eab893', 5)
    o += _torso(110, 214, 74, 92, '#e8960c') + _s('M156 252L156 88', _I, 5)
    o += _p('M60 132Q66 70 156 64Q254 62 260 132Q244 116 226 132Q208 116 190 132Q172 116 156 132Q138 116 120 132Q102 116 88 132Q74 118 60 132Z', _B) + _s('M156 65Q126 80 120 130M156 65Q186 80 190 130', _I, 2.2) + _s('M156 63L156 54', _I, 4)
    o += _head(108, 178, .74, 'noa', 'open', 'up', 'smirk') + _limb('M136 236Q148 250 154 240', '#e8960c', 14) + _hand(156, 236, SK['noa'], 9)
    o += _p('M360 236Q344 234 346 218Q348 204 364 206Q368 186 388 190Q408 186 412 206Q430 206 430 222Q430 236 414 236Z', '#8d98b3') + _s('M376 208L386 213M406 208L396 213', _I, 3.6) + _fe(382, 218, 3.4, 3.8, _I) + _fe(400, 218, 3.4, 3.8, _I) + _s('M384 229Q391 224 398 229', _I, 3)
    o += _s('M376 238L368 262L360 264M400 238L406 264L398 268', _I, 3.6) + _s('M352 244L346 256M420 244L414 256', _B, 3) + _s('M438 214L444 214M436 226L446 226', '#5d6a86', 2.6)
    o += _bub(6, 4, 186, 'סתם, ליתר ביטחון', (68, 166), 21, 'b', 28)
    return o
T6['umbrella'] = (448, 314, _umbrella())


# 15. fifteen days
def _suitcase():
    o = _floor(430, 312)
    o += _p('M54 226Q150 196 262 222L268 244L46 246Z', '#c98d4a') + _p('M44 252L270 250L264 306L52 306Z', '#d9a066') + _s('M52 246Q100 256 150 246Q206 256 264 244', _I, 3) + _s('M92 254L90 304M222 252L224 304', _I, 2.6) + _r(136, 254, 40, 14, '#8a5a2b', 4)
    o += _limb('M56 244Q24 244 20 278', '#6d4df2', 13) + _p('M12 276L28 278L26 292L10 290Z', '#a994f7', _I, 2.4) + _limb('M246 246Q286 246 292 280', _G, 13) + _p('M284 280L300 278L302 292L286 294Z', '#7fd3c8', _I, 2.4)
    o += _s('M262 238L304 224', _I, 8) + _p('M232 240Q240 220 264 226L268 244Z', '#8d98b3') + _p('M60 238L44 214L66 224L70 206L80 234Z', '#fffdf2', _I, 2.4)
    o += _p('M180 276L240 268L244 294L184 302Z', _W, _I, 2.6) + _t(213, 292, '15 ימים', 17, _R, -7) + _s('M180 276L168 266', _I, 2.4)
    o += _belly(152, 172, 62, 54, '#2f8f86') + _limb('M118 212Q84 224 76 262', '#3b4f7d', 19) + _limb('M182 212Q216 220 226 256', '#3b4f7d', 19) + _p('M58 262L86 264L84 278L52 278ZM212 258L240 254L248 266L214 272Z', _DARK, _I, 2.6)
    o += _p('M126 116Q100 104 88 118Q76 132 56 120L54 140Q76 150 92 138Q104 128 126 136Z', '#d8432f') + _s('M62 124L60 138', _W, 2.4) + _head(152, 84, .8, 'olaf', 'happy', 'up', 'grin')
    o += _limb('M100 156Q72 178 92 202', '#2f8f86', 16) + _hand(96, 206, SK['olaf'], 10) + _limb('M204 156Q246 162 262 132', '#2f8f86', 16) + _hand(264, 126, SK['olaf'], 10) + _limb('M270 122L282 116', SK['olaf'], 7)
    o += _lines((40, 208, 28, 198), (280, 208, 292, 200), (34, 232, 20, 230), c=_R, w=3.4)
    o += _torso(368, 214, 74, 98, '#e8960c') + _head(366, 160, .82, 'noa', 'wide', 'flat', 'flat', True) + _limb('M334 238Q320 268 352 270', '#e8960c', 14) + _limb('M402 238Q418 264 380 276', '#e8960c', 14) + _hand(354, 270, SK['noa'], 9)
    o += _bub(196, 4, 230, ['זה נכנס,', 'רק תשבי גם את'], (190, 90), 21, 'b', 222)
    return o
T6['suitcase'] = (430, 318, _suitcase())

# ---------------------------------------------------------------- six wide openers. Order of the hand: right to left, one character at a time.
_SLIM = True          # from here on: Noa's curls are one outline


def _slim(x):
    """Joins neighbouring detail strokes of the same pen (two eyebrows, three beard lines) into one stroke. Outlines of fills stay apart."""
    out = []; prev = ''
    for e in _re.findall(r'<text.*?</text>|<[^>]+>', x, _re.S):
        m = _re.match(r'<path class="(\w)" d="([^"]*)"(.*)/>$', e); d = m.group(2) if m else None
        free = bool(m) and m.group(1) == 's' and not (prev and prev[0] == 'f' and prev[1] == d)
        if free and out and out[-1][1] and out[-1][3] == m.group(3): out[-1][2] += d
        else: out.append([e if not free else '', free, d, m.group(3) if m else ''])
        prev = (m.group(1), d) if m else ''
    return ''.join(f'<path class="s" d="{o[2]}"{o[3]}/>' if o[1] else o[0] for o in out)


def _band(pts, gap=15, n=12):
    """A paper strip along points (x, y, width). Returns the outline and the written lines on it."""
    q = [pts[0]] + list(pts) + [pts[-1]]; c = []
    for i in range(1, len(q) - 2):
        for j in range(n):
            t = j / n; a, b, e, f = q[i - 1:i + 3]
            c.append([.5 * (2 * b[z] + (e[z] - a[z]) * t + (2 * a[z] - 5 * b[z] + 4 * e[z] - f[z]) * t * t + (3 * b[z] - a[z] - 3 * e[z] + f[z]) * t ** 3) for z in range(3)])
    c.append(list(pts[-1])); up, dn, ln, run = [], [], '', 0
    for i, (x, y, w) in enumerate(c):
        x0, y0 = c[max(i - 1, 0)][:2]; x1, y1 = c[min(i + 1, len(c) - 1)][:2]; r = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5 or 1; nx, ny = -(y1 - y0) / r, (x1 - x0) / r
        up.append(f'{x + nx * w / 2:.1f} {y + ny * w / 2:.1f}'); dn.append(f'{x - nx * w / 2:.1f} {y - ny * w / 2:.1f}')
        run += ((x - x0) ** 2 + (y - y0) ** 2) ** .5
        if run > max(gap * w / 40, 5) and w > 9 and i < len(c) - 2: run = 0; ln += f'M{x + nx * w * .3:.1f} {y + ny * w * .3:.1f}L{x - nx * w * .28:.1f} {y - ny * w * .28:.1f}'
    return 'M' + 'L'.join(up + dn[::-1]) + 'Z', ln


def _note(x, y, c=_I, k=1.0): return _fe(x, y, 5.5 * k, 4.4 * k, c) + _s(f'M{x + 5 * k:.1f} {y}L{x + 5 * k:.1f} {y - 20 * k:.1f}Q{x + 13 * k:.1f} {y - 16 * k:.1f} {x + 14 * k:.1f} {y - 8 * k:.1f}', c, 2.8)
def _shoes(*q): return ''.join(_p(f'M{x - 13} {y}L{x + 13} {y}Q{x + 13} {y - 12} {x} {y - 12}Q{x - 13} {y - 12} {x - 13} {y}Z', _DARK, _I, 2.4) for x, y in q)
def _legs(y0, y1, *xs): return ''.join(_limb(f'M{x} {y0}L{x} {y1 - 8}', '#3b4f7d', 17) for x in xs) + _shoes(*[(x, y1) for x in xs])


# opener 2: what goes in
def _op2():
    o = _floor(500, 310)
    o += _legs(256, 308, 400, 440) + _belly(420, 216, 54, 52, '#2f8f86') + _p('M438 160Q462 152 470 168Q478 180 494 170L494 190Q474 198 462 184Q454 176 436 180Z', '#d8432f') + _head(416, 126, .78, 'olaf', 'happy', 'up', 'grin', True)
    o += _limb('M462 196Q490 208 484 240', '#2f8f86', 16) + _hand(483, 246, SK['olaf'], 10)
    o += _limb('M386 204Q374 232 362 206', '#2f8f86', 16)
    o += _bub(270, 6, 224, 'רק כמה דברים קטנים.', (404, 72), 21, 'b', 392)
    o += _torso(236, 208, 72, 100, '#e8960c') + _head(236, 158, .82, 'noa', 'open', 'flat', 'flat', False)
    o += _limb('M206 232Q188 270 224 268', '#e8960c', 14) + _limb('M268 232Q290 264 268 270', '#e8960c', 14) + _r(228, 244, 38, 40, _W, 4, _I, 2.6) + _f('M230 246L264 246L264 255L230 255Z', _R) + _t(247, 275, '15', 19) + _hand(226, 268, SK['noa'], 8) + _hand(268, 270, SK['noa'], 8)
    o += _r(44, 84, 82, 224, '#dff0fb', 2) + _p('M46 232Q74 204 124 222L124 306L46 306Z', '#a9d9a2', '#4b9a56', 2.4) + _p('M44 84L10 70L10 318L44 308Z', '#c98d4a') + _e(20, 200, 3.4, 3.4, '#ffd46b', _I, 2)
    d, ln = _band([(350, 196, 42), (322, 146, 42), (282, 108, 43), (234, 94, 44), (186, 108, 43), (160, 160, 40), (152, 220, 36), (136, 272, 30), (106, 286, 20), (76, 268, 14), (98, 246, 9), (76, 232, 6), (88, 220, 3)])
    return o + _p(d, '#fffdf2', _I, 2.8) + _s(ln, '#5d6a86', 2.4) + _p('M326 206L370 180L376 190L332 216Z', '#c98d4a', _I, 2.6) + _hand(360, 196, SK['olaf'], 10)
T6['op2'] = (504, 324, _slim(_op2()))


# opener 3: the plan is an order
def _op3():
    o = _floor(520, 310)
    o += _p('M388 270L500 270L510 308L378 308Z', '#c98d4a') + _torso(444, 172, 72, 98, '#e8960c') + _head(442, 122, .82, 'noa', 'open', 'angry', 'shout', True)
    o += _limb('M474 198Q506 190 500 146', '#e8960c', 14) + _s('M498 142L510 66', _I, 4) + _hand(500, 138, SK['noa'], 9) + _limb('M412 198Q396 214 376 190', '#e8960c', 14) + _limb('M372 182L366 168M374 182L376 164M378 182L386 168', SK['noa'], 5) + _hand(374, 186, SK['noa'], 10)
    o += _bub(306, 8, 104, 'עוד לא!', (412, 104), 22, 'b', 384)
    o += _torso(302, 218, 72, 90, '#5d7fa8') + _head(302, 172, .74, 'ron', 'happy', 'up', 'grin') + _s('M276 220L340 262', _I, 4)
    o += _g(-14, 302, 262, _r(244, 246, 116, 34, '#dfe6f5', 6) + _s(''.join(f'M{x} {y}L{x + 4} {y}' for y, q in ((255, range(254, 350, 11)), (263, range(254, 350, 11)), (271, range(276, 330, 11))) for x in q), '#5d6a86', 4))
    o += _limb('M272 236Q250 256 270 268', '#5d7fa8', 14) + _hand(274, 268, SK['ron'], 9) + _limb('M332 236Q352 240 334 252', '#5d7fa8', 14) + _hand(330, 254, SK['ron'], 9) + ''.join(_fe(x, y, 6.6, 5.2, _R) for x, y in ((262, 112), (288, 90), (244, 80))) + _s(''.join(f'M{x + 6} {y}L{x + 6} {y - 24}Q{x + 16} {y - 19} {x + 17} {y - 10}' for x, y in ((262, 112), (288, 90), (244, 80))), _R, 3)
    o += _torso(180, 224, 72, 84, '#ffffff', True) + _head(180, 184, .66, 'cook', 'side', 'worry', '', True)
    for a, x, h in (('M210 246Q222 278 224 256', 225, 232), ('M150 246Q138 278 136 256', 135, 232)): o += _limb(a, '#ffffff', 13) + _e(x, h, 21, 22, '#aab4ca') + _e(x, h, 5, 5, _O, _I, 2.2) + _hand(x, h + 22, SK['cook'], 8)
    o += _torso(60, 222, 68, 86, '#2f8f86', True) + _head(60, 176, .74, 'dana', 'open', 'up', 'o')
    o += _limb('M28 246Q18 284 48 284', '#2f8f86', 14) + _fe(68, 280, 32, 22, '#c9d3ea') + _se(68, 280, 32, 22) + _hand(40, 283, SK['dana'], 8) + _limb('M95 244Q114 240 108 214', '#2f8f86', 14) + _s('M108 212L100 184', '#6b7690', 4) + _fe(98, 178, 6, 9, '#6b7690') + _hand(108, 212, SK['dana'], 8) + _tag(62, 240)
    return o
T6['op3'] = (520, 324, _slim(_op3()))


# opener 4: a change in the middle
def _op4():
    o = _p('M56 226L134 226Q156 262 128 296Q90 306 8 300L8 270Z', '#f3dcb5') + _p('M134 226L494 226L494 318L8 318L8 300Q90 306 128 296Q156 262 134 226Z', '#8fbff5', _B) + _s('M56 226L56 34', _I) + _s('M210 250L262 250M224 262L250 262M190 300L236 300', _W, 4)
    o += _s('M448 304L462 300M474 288L488 284', '#2457a8', 9)
    o += _g(13, 428, 150, _r(376, 92, 108, 116, '#8a5a2b', 5) + _r(370, 142, 120, 24, _W, 3, _I, 2.6) + _s(''.join(f'M{x} 144L{x} 164' for x in range(382, 488, 12)), _I, 2) + _s(''.join(f'M{x} 145L{x} 154' for x in (394, 406, 430, 442, 454, 478)), _I, 6) + _s('M390 102L470 102L470 132L390 132ZM390 176L470 176L470 202L390 202Z', '#5a3722', 2.4))
    o += _limb('M382 258Q398 280 410 292', '#3b4f7d', 18) + _limb('M348 258Q328 272 326 292', '#3b4f7d', 18) + _shoes((410, 304), (322, 304)) + _belly(364, 220, 50, 48, '#2f8f86') + _s('M404 176Q356 176 330 246', '#5a3722', 6)
    o += _head(334, 142, .74, 'olaf', 'happy', 'up', 'grin', True) + _limb('M392 206Q430 232 446 212', '#2f8f86', 16) + _hand(450, 208, SK['olaf'], 10) + _limb('M330 214Q296 224 282 198', '#2f8f86', 16) + _hand(280, 192, SK['olaf'], 10) + _note(270, 122, _O, 1.1)
    o += _bub(186, 8, 132, 'איפה לשים?', (314, 98), 21, 'b', 284)
    o += _legs(250, 290, 74, 98) + _torso(86, 178, 66, 80, '#5d7fa8') + _head(86, 132, .74, 'ron', 'wide', 'worry', 'wavy')
    o += _limb('M58 202Q30 214 28 176', '#5d7fa8', 14) + _hand(28, 170, SK['ron'], 9) + _limb('M114 200Q142 210 146 186', '#5d7fa8', 14) + _s('M147 184L152 150L178 146', _I, 4) + _r(166, 126, 18, 44, _B, 6) + _hand(147, 184, SK['ron'], 9) + _drops((44, 88), (32, 108), (176, 176))
    o += _p('M20 262L52 262L48 292L24 292Z', '#c9d3ea', _I, 2.6) + _e(36, 262, 16, 5, _B, _I, 2.4)
    return o
T6['op4'] = (502, 326, _slim(_op4()))


# opener 5: test first, then cross
def _op5():
    o = _p('M340 238L508 238L508 320L364 320Q346 290 356 270Z', '#cfa873') + _s('M352 244L500 244', '#4b9a56', 6)
    o += _legs(212, 238, 452, 480) + _belly(466, 186, 40, 38, '#2f8f86') + _head(464, 116, .66, 'olaf', 'happy', 'up', 'grin', True)
    o += _g(-6, 392, 160, _r(364, 156, 34, 30, '#f6c56b', 3, _I, 2.6)) + _r(398, 150, 28, 36, '#f3a88f', 3, _I, 2.6) + _g(5, 390, 138, _r(372, 126, 36, 28, '#9db8e8', 3, _I, 2.6))
    o += _p('M354 184L432 184L424 218L364 218Z', '#d9534a') + _e(374, 226, 10, 10, _W) + _e(414, 226, 10, 10, _W) + _s('M430 188L444 176', _I, 5) + _limb('M436 170Q428 190 442 180', '#2f8f86', 13) + _hand(445, 175, SK['olaf'], 8)
    for i, (x, y) in enumerate([(318, 239), (266, 248), (210, 251), (154, 248), (102, 239)]): L = _L(x, y, .74); o += L.p('M-44 0Q0 26 44 0Q30 18 0 18Q-30 18 -44 0Z', '#e6ebf5', 2.6) + L.e(0, 0, 44, 9, _W if i % 2 else '#dff5e6', 2.6)
    o += _s('M136 296Q150 286 164 296Q178 306 192 296Q206 286 220 296Q234 306 248 296Q262 286 276 296Q290 306 304 296M176 314Q190 304 204 314Q218 324 232 314Q246 304 260 314', _B, 3)
    o += _limb('M196 176Q176 194 192 212', '#3b4f7d', 16) + _limb('M224 176Q242 194 228 212', '#3b4f7d', 16) + _shoes((190, 226), (228, 226)) + _torso(210, 134, 60, 48, '#e8960c') + _head(210, 94, .7, 'noa', 'open', 'up', 'grin')
    o += _limb('M236 152Q264 154 268 126', '#e8960c', 13) + _hand(268, 120, SK['noa'], 8) + _limb('M184 152Q156 154 152 128', '#e8960c', 13) + _g(-12, 144, 96, _r(126, 74, 38, 48, '#fffdf2', 4, _I, 2.6) + _s('M134 98L142 107L156 88', _G, 4.6)) + _hand(151, 124, SK['noa'], 8)
    o += _lines((166, 222, 152, 212), (254, 222, 268, 212), (160, 236, 144, 232), (258, 236, 274, 232), c=_R, w=3.6)
    o += _bub(262, 6, 140, 'עכשיו אפשר.', (250, 98), 21, 'b', 288)
    o += _p('M4 238L82 238Q74 280 60 320L4 320Z', '#cfa873') + _s('M12 244L74 244', '#4b9a56', 6)
    o += _torso(46, 190, 58, 48, '#5d7fa8') + _head(46, 150, .68, 'ron', 'closed', 'worry', 'wavy') + _limb('M24 208Q4 186 36 150', '#5d7fa8', 13) + _hand(39, 145, SK['ron'], 10) + _limb('M70 208Q92 186 66 152', '#5d7fa8', 13) + _hand(62, 146, SK['ron'], 10) + _drops((92, 118))
    return o
T6['op5'] = (512, 326, _slim(_op5()))


# opener 6: the red thread
def _op6():
    o = _floor(520, 314)
    o += _legs(272, 312, 444, 478) + _belly(462, 240, 46, 44, '#2f8f86') + _head(460, 164, .7, 'olaf', 'up', 'up', 'grin', True) + _limb('M500 226Q514 252 494 262', '#2f8f86', 14) + _hand(490, 262, SK['olaf'], 9)
    o += _p('M424 78Q402 78 406 58Q396 38 418 32Q424 10 448 16Q470 2 484 20Q508 20 504 44Q516 64 494 72Q482 88 462 80Q442 92 424 78Z', _W, _I, 2.8) + _e(478, 97, 6, 5, _W, _I, 2.4)
    o += _p('M446 58C446 50 436 46 436 36C436 14 474 14 474 36C474 46 464 50 464 58Z', '#ffd94f', _I, 2.6) + _p('M446 58L464 58L462 68L448 68Z', '#aab4ca', _I, 2.4)
    o += _torso(344, 214, 66, 98, '#e8960c') + _head(344, 168, .74, 'noa', 'open', 'up', 'smile', True) + _r(318, 238, 52, 60, '#fffdf2', 4, _I, 2.6) + _s('M327 250L361 250M327 284L352 284', '#5d6a86', 2.8) + _limb('M314 234Q296 268 316 276', '#e8960c', 13) + _hand(319, 276, SK['noa'], 8) + _limb('M376 234Q394 264 374 274', '#e8960c', 13) + _hand(370, 274, SK['noa'], 8)
    o += _torso(228, 212, 66, 60, '#5d7fa8') + _head(228, 164, .74, 'ron', 'wide', 'one', 'o', True) + _p('M122 268L286 268L286 280L122 280Z', '#e9c9a0') + _s('M134 280L134 312M274 280L274 312', _I, 4)
    o += _r(128, 196, 76, 56, _I, 6) + _f('M135 203L197 203L197 245L135 245Z', '#e8f1ff') + _f('M142 210L170 210L170 214L142 214ZM142 234L160 234L160 238L142 238Z', _G) + _p('M158 252L174 252L178 268L154 268Z', '#c9d3ea', _I, 2.4) + _limb('M254 232Q272 262 244 262', '#5d7fa8', 13) + _hand(240, 262, SK['ron'], 8)
    o += _bub(120, 6, 226, 'אז לזה זה היה קשור.', (208, 108), 21, 'b', 226)
    o += _torso(60, 220, 68, 92, '#2f8f86', True) + _head(60, 172, .74, 'dana', 'happy', 'up', 'grin') + _limb('M32 242Q-4 190 24 84', '#2f8f86', 13) + _limb('M88 242Q126 190 94 76', '#2f8f86', 13)
    o += _p('M14 60L30 44L50 64L94 14L112 30L52 98Z', '#35b36a', '#14693a', 3.4) + _hand(25, 76, SK['dana'], 9) + _hand(91, 66, SK['dana'], 9) + _tag(60, 274, 1.15)
    return o + _s('M455 68C440 128 398 112 398 170C398 226 372 262 344 266C318 270 322 256 336 258C352 262 300 300 280 246C268 214 240 226 210 224C188 222 172 230 164 224C156 216 172 210 176 222C178 238 118 246 116 190C114 140 84 120 60 78', '#e0263c', 4.6)
T6['op6'] = (522, 328, _slim(_op6()))


# the coffee break
def _brk():
    o = _floor(520, 314)
    o += _belly(464, 256, 46, 44, '#2f8f86') + _limb('M440 286Q424 300 414 300', '#3b4f7d', 17) + _limb('M486 288Q498 300 500 300', '#3b4f7d', 17) + _shoes((410, 312), (504, 312)) + _g(12, 462, 184, _head(462, 180, .7, 'olaf', 'closed', None, '', True)) + _limb('M430 238Q428 268 456 264', '#2f8f86', 14) + _limb('M498 238Q504 270 472 268', '#2f8f86', 14) + _hand(464, 266, SK['olaf'], 10) + _t(484, 116, 'z', 24, '#5d6a86') + _t(502, 94, 'z', 30, '#5d6a86')
    o += _limb('M352 224Q326 190 340 120', '#e8960c', 13) + _hand(341, 114, SK['noa'], 9) + _limb('M396 224Q424 190 408 120', '#e8960c', 13) + _hand(407, 114, SK['noa'], 9) + _torso(374, 212, 64, 100, '#e8960c') + _head(374, 166, .74, 'noa', 'closed', None, 'shout', True)
    o += _torso(248, 150, 70, 44, '#ffffff') + _head(248, 110, .62, 'cook', 'tired', 'flat', '', True)
    o += _p('M310 218Q352 214 344 252Q338 280 306 276L306 262Q326 262 328 246Q328 232 310 234Z', '#c43a2a') + _p('M196 186L306 186Q322 250 314 312L188 312Q180 250 196 186Z', '#d8432f') + _p('M190 176L312 176L312 190L190 190Z', '#a53321') + _p('M222 240L272 240Q272 276 247 276Q222 276 222 240Z', _W, _I, 2.6) + _s('M236 232Q230 224 236 216M250 232Q244 224 250 216', _W, 3)
    o += _s('M296 166Q284 148 296 132Q308 116 296 98M318 162Q306 144 318 126Q330 108 318 84', '#8d98b3', 4)
    o += _limb('M222 170Q196 176 190 152', '#ffffff', 13) + _s('M194 146L168 158', '#6b7690', 5) + _p('M144 152L172 152Q172 172 158 172Q144 172 144 152Z', '#aab4ca', _I, 2.6) + _hand(192, 148, SK['cook'], 8) + _s('M150 170Q146 196 148 222', '#6b3f1d', 6)
    o += _bub(98, 6, 118, 'עשר דקות.', (214, 116), 21, 'b', 186)
    o += _torso(100, 220, 64, 92, '#5d7fa8') + _g(-10, 100, 178, _head(100, 176, .72, 'ron', 'closed', None, 'o')) + _limb('M126 242Q138 262 146 250', '#5d7fa8', 13) + _r(136, 222, 26, 28, _W, 4, _I, 2.6) + _hand(144, 250, SK['ron'], 8)
    o += _torso(36, 236, 56, 76, '#2f8f86', True) + _g(16, 40, 200, _head(38, 198, .66, 'dana', 'closed', None, 'smile')) + _tag(36, 266, 1.02) + _t(20, 134, 'z', 24, '#5d6a86') + _t(38, 112, 'z', 30, '#5d6a86')
    return o
T6['brk'] = (522, 328, _slim(_brk()))

# ---------------------------------------------------------------- small comics, about 230 x 170, 12 to 25 strokes
_MINI = True          # both eyes are one stroke, the label of the program is larger


def _mini(x):
    """_slim, after every ellipse became a path, so that a pair of glasses is one stroke."""
    def g(m):
        k, a, b, r, q, rest = m.groups(); a, b, r, q = map(float, (a, b, r, q))
        d = f'M{a - r:.1f} {b:.1f}A{r:.1f} {q:.1f} 0 1 1 {a + r:.1f} {b:.1f}A{r:.1f} {q:.1f} 0 1 1 {a - r:.1f} {b:.1f}Z'
        return f'<path class="{k}" d="{d}"{rest}' + (' stroke-linecap="round" stroke-linejoin="round"' if k == 's' else '') + '/>'
    return _slim(_re.sub(r'<ellipse class="(\w)" cx="([^"]+)" cy="([^"]+)" rx="([^"]+)" ry="([^"]+)"([^>]*?)/>', g, x))


def _press_hand(x, y, k=1.0, skin='#d79c66', c='#5d7fa8'):
    """A hand from above, the finger tip at x, y."""
    L = _L(x, y, k)
    return L.p('M-4 -76L40 -72L50 -112L-6 -112Z', c) + L.p('M-9 -8Q-9 4 0 4Q9 4 9 -8L9 -32Q30 -26 42 -36Q48 -54 42 -72Q20 -84 -4 -78Q-14 -66 -11 -48Z', skin) + L.l('M9 -32L9 -46M20 -30L20 -45M31 -31L31 -45', 2.4)
def _note1(x, y, a=26, c='#ffe27a', rot=0): return _g(rot, x, y, _r(x - a / 2, y - a / 2, a, a, c, 2, _I, 2.6))


# group A: the evening the tablet froze
def _night1():
    o = _torso(150, 100, 58, 64, '#2f8f86', True) + _head(148, 64, .64, 'dana', 'side', 'one', 'smirk', True)
    o += _limb('M127 116Q98 132 113 150', '#2f8f86', 12) + _hand(116, 152, SK['dana'], 7) + _limb('M174 116Q198 122 204 90', '#2f8f86', 12)
    o += _g(14, 210, 54, _r(195, 32, 30, 42, '#fffdf2', 3, _I, 2.8) + _s('M201 48L219 48M201 58L219 58', '#5d6a86', 2.6)) + _hand(204, 84, SK['dana'], 8) + _s('M184 150Q208 142 216 106', _O, 3.4) + _tag(152, 141, .96)
    o += _p('M4 132L98 132L98 164L4 164Z', '#e9c9a0') + _t(51, 156, '4', 24)
    o += _p('M12 58L74 58L90 46L90 118L76 130L12 130Z', '#cdeefb', '#4aa3d8') + _r(26, 70, 38, 50, '#5d7fa8', 5, _I, 2.6) + _f('M31 76L59 76L59 112L31 112Z', '#e8f4ff') + _s('M12 58L28 46L90 46M76 60L76 128', '#4aa3d8', 2.6) + _s('M45 84L45 104M36 89L54 99M54 89L36 99', '#4aa3d8', 3)
    return o
T6['night1'] = (230, 170, _mini(_night1()))


def _night2():
    o = _torso(160, 122, 70, 42, '#ffffff', True) + _head(160, 88, .62, 'cook', 'wide', 'up', '', True)
    o += _limb('M190 138Q216 134 212 106', '#ffffff', 13) + _hand(212, 102, SK['cook'], 8) + _limb('M130 138Q112 146 106 124', '#ffffff', 13)
    o += _g(-14, 48, 66, _p('M28 44L68 44L68 90L28 90Z', '#fffdf2', _I, 2.8) + _s('M35 56L60 56M35 66L60 66M35 76L52 76', '#5d6a86', 2.8))
    o += _s('M104 118Q92 84 66 60M104 118Q74 112 58 86', '#6b7690', 5) + _hand(105, 120, SK['cook'], 9)
    return o + _s('M4 96L20 90M4 116L28 106M12 134L36 120', _B, 3.4)
T6['night2'] = (230, 170, _mini(_night2()))


def _night3():
    o = _torso(166, 102, 58, 62, '#2f8f86', True) + _head(164, 66, .64, 'dana', 'happy', 'up', 'smile', True)
    o += _limb('M190 118Q212 130 206 112', '#2f8f86', 12) + _g(10, 210, 88, _r(195, 70, 30, 36, '#fffdf2', 2, _I, 2.8) + _s('M201 82L219 82M201 92L214 92', '#5d6a86', 2.6)) + _hand(205, 110, SK['dana'], 8) + _tag(166, 143, .96)
    o += _f('M2 160Q50 146 104 160Q54 172 2 160Z', '#a9dcf5') + _r(18, 28, 78, 126, _I, 10) + _f('M26 38L88 38L88 142L26 142Z', '#e8f1ff') + _s('M36 70L52 88L80 50', '#1fa45b', 8)
    o += _p('M12 104Q56 118 102 104L102 122Q56 136 12 122Z', '#d8432f') + _p('M30 124L50 128L46 156L28 154Z', '#d8432f') + _limb('M142 118Q122 130 112 106', '#2f8f86', 12) + _limb('M108 98L96 88', SK['dana'], 6) + _hand(110, 101, SK['dana'], 8)
    return o
T6['night3'] = (230, 170, _mini(_night3()))


def _night4():
    o = _belly(170, 150, 40, 34, '#2f8f86') + _head(168, 88, .58, 'olaf', 'happy', 'up', 'grin', True) + _limb('M196 134Q216 134 214 112', '#2f8f86', 12)
    o += _p('M202 76L228 76L224 108L206 108Z', '#fff', _I, 2.8) + _f('M204 88L226 88L223 106L207 106Z', '#f0a93a') + _hand(214, 108, SK['olaf'], 7)
    o += _bub(88, 3, 104, 'ועוד אחד?', (158, 52), 20, 'b', 154)
    o += _torso(50, 126, 54, 58, '#e8960c') + _head(50, 92, .6, 'noa', 'open', 'one', 'smirk')
    o += _r(80, 112, 38, 48, '#fffdf2', 3) + _t(99, 147, '8', 32, _R) + _limb('M70 142Q80 160 88 154', '#e8960c', 11) + _hand(88, 153, SK['noa'], 7)
    return o
T6['night4'] = (230, 188, _mini(_night4()))

# group B: the trial evening
def _trial1():
    o = _torso(172, 122, 68, 42, '#ffffff', True) + _head(172, 88, .62, 'cook', 'closed', 'one', '', True)
    o += _p('M4 54L74 54L74 108L4 108Z', _I) + _f('M10 60L68 60L68 102L10 102Z', '#e8f1ff') + _s('M30 78L33 78M37 78L41 78M45 78L48 78M32 84L36 84M40 84L43 84', _I, 2) + _p('M32 108L46 108L52 124L26 124Z', '#c9d3ea', _I, 2.6) + _s('M2 126L92 126M12 128L12 164M80 128L80 164', _I, 4)
    o += _p('M160 74L130 72L130 94L160 90Z', '#c98d4a') + _p('M130 68L86 62L86 104L130 98Z', _O) + _s('M94 62L94 104', _I, 2.6)
    o += _limb('M142 138Q116 138 118 108', '#ffffff', 13) + _hand(118, 102, SK['cook'], 8) + _limb('M202 138Q224 150 200 158', '#ffffff', 12) + _hand(197, 157, SK['cook'], 7)
    return o
T6['trial1'] = (230, 170, _mini(_trial1()))


def _trial2():
    o = _s('M154 156L154 174M96 156L96 174M160 154L160 98', '#8a5a2b', 5) + _p('M88 149L164 149L164 158L88 158Z', '#c98d4a') + _limb('M114 138L114 143', '#3b4f7d', 12) + _limb('M136 138L136 143', '#3b4f7d', 12)
    o += _limb('M146 102Q164 78 158 40', '#2f8f86', 11) + _torso(125, 90, 54, 52, '#2f8f86', True) + _head(122, 62, .52, 'dana', 'up', 'worry', 'o')
    o += _g(16, 164, 22, _r(140, 8, 48, 30, _I, 5) + _f('M145 13L183 13L183 33L145 33Z', '#dfeafd')) + _hand(158, 40, SK['dana'], 7) + _limb('M102 104Q82 106 82 84', '#2f8f86', 11) + _hand(82, 80, SK['dana'], 7) + _tag(125, 127, .96)
    o += _s('M200 20Q208 32 200 44M210 12Q223 32 210 52', _G, 4)
    return o + _p('M4 120L76 120L76 129L4 129Z', '#e9c9a0') + _s('M14 130L14 174M66 130L66 174', _I, 4) + _r(24, 82, 32, 38, _W, 4) + _t(40, 110, '9', 26, _R)
T6['trial2'] = (230, 180, _mini(_trial2()))


def _face(x, y, k=1.0): return _s(f'M{x - 11 * k:.1f} {y}L{x - 11 * k:.1f} {y + 3}M{x + 11 * k:.1f} {y}L{x + 11 * k:.1f} {y + 3}', _I, 6) + _s(f'M{x - 10 * k:.1f} {y + 13 * k:.1f}Q{x} {y + 23 * k:.1f} {x + 10 * k:.1f} {y + 13 * k:.1f}', _I, 3)
def _trial3():
    o = _s('M166 142L166 162L158 162M186 142L186 162L194 162', _I, 4) + _p('M146 18L206 18L206 146L196 138L186 146L176 138L166 146L156 138L146 146Z', '#fffdf2') + _t(176, 44, '₪', 24, _R) + _face(176, 66) + _s('M156 104L196 104M156 116L196 116M156 127L182 127', '#8d98b3', 3)
    o += _p('M30 42L88 42L88 66L30 66Z', _I) + _f('M36 48L82 48L82 60L36 60Z', '#a5e8c4') + _p('M22 66L96 66L106 126L12 126Z', '#6fb1ef') + _face(59, 84) + _p('M8 126L110 126L110 156L8 156Z', '#4a8fd6') + _s('M48 141L70 141', _I, 5) + _s('M22 158L22 164M96 158L96 164', _I, 5)
    o += _limb('M100 96Q112 108 122 98', '#6fb1ef', 9) + _limb('M146 92Q136 106 128 98', '#fffdf2', 9) + _hand(120, 98, '#6fb1ef', 8) + _hand(131, 97, '#fffdf2', 8)
    return o + _s('M125 80L125 70M112 82L106 74M138 82L144 74', _O, 3.6)
T6['trial3'] = (230, 170, _mini(_trial3()))


def _trial4():
    o = _r(128, 124, 94, 40, '#c9d3ea', 7) + _p('M150 124Q150 108 174 108Q198 108 198 124Z', _R) + _press_hand(174, 104, .88, SK['dana'], '#2f8f86')
    o += _s('M152 96Q142 88 144 76M140 102Q126 90 130 70', _R, 3.6) + _t(132, 56, '×2', 26, _R)
    o += _p('M4 138L122 138L122 150L4 150Z', '#8d98b3') + _s('M20 152L20 164M104 152L104 164', _I, 4) + _pasta(54, 118, .98) + _s('M104 104L116 104M106 116L122 116', _B, 3.4) + _t(54, 74, '×1', 26, '#1c8a4c')
    return o
T6['trial4'] = (230, 170, _mini(_trial4()))

# group C: beside the sorting exercises. Neutral on purpose: nothing here hints at an answer.
def _so1():
    o = _r(18, 12, 164, 152, '#e3e9f6', 5) + _f('M30 100L170 100L170 156L30 156Z', '#3a4668') + _p('M58 156L58 120Q58 84 100 84Q142 84 142 120L142 156Z', SK['cook'])
    o += _fe(84, 118, 11, 12, _W) + _fe(116, 118, 11, 12, _W) + _se(84, 118, 11, 12, _I, 2.6) + _se(116, 118, 11, 12, _I, 2.6) + _fe(80, 120, 4.6, 5, _I) + _fe(112, 120, 4.6, 5, _I)
    o += _p('M100 138C88 130 66 134 54 150C72 154 90 153 100 146C110 153 128 154 146 150C134 134 112 130 100 138Z', '#4a3326')
    o += _p('M28 22L172 22L172 104L28 104Z', '#b9c1d2') + _s('M30 38L170 38M30 54L170 54M30 70L170 70M30 86L170 86', '#6b7690', 2.6)
    for x in (48, 152): o += _p(f'M{x - 14} 98Q{x - 14} 90 {x - 7} 90Q{x} 90 {x} 98Q{x} 90 {x + 7} 90Q{x + 14} 90 {x + 14} 98L{x + 14} 112L{x - 14} 112Z', SK['cook'], _I, 2.6)
    return o + _p('M8 156L192 156L192 172L8 172Z', '#c9d3ea')
T6['so1'] = (200, 184, _mini(_so1()))


def _so2():
    o = _prog(100, 40, .98, 'up', 'o', 8)
    o += _limb('M144 140Q176 120 142 46', '#8d98b3', 9) + _hand(138, 42, '#dfe6f5', 8) + _s('M124 32L118 24M136 28L134 18M148 30L152 22', _O, 3.4) + _limb('M56 140Q40 150 46 128', '#8d98b3', 9) + _hand(46, 126, '#dfe6f5', 8)
    for x in (26, 174): o += _p(f'M{x - 16} 156Q{x - 16} 140 {x} 140Q{x + 16} 140 {x + 16} 156Z', '#c3cbdc') + _r(x - 24, 156, 48, 22, '#eef1f8', 5)
    return o + _t(84, 30, '?', 30, _I)
T6['so2'] = (200, 186, _mini(_so2()))


def _so3():
    o = _torso(100, 142, 58, 44, '#e8960c') + _head(100, 106, .66, 'noa', 'up', 'up', 'grin')
    o += _limb('M126 158Q156 166 160 138', '#e8960c', 12) + _hand(161, 132, SK['noa'], 8) + _limb('M74 158Q44 166 40 138', '#e8960c', 12) + _hand(39, 132, SK['noa'], 8)
    for x, y, a in ((166, 98, 12), (146, 50, -14), (100, 24, 8), (54, 50, 16), (33, 98, -10)): o += _note1(x, y, 28, '#ffe27a', a)
    return o + _s('M172 76Q170 70 166 66M130 32Q124 28 120 27M80 27Q74 29 70 32M34 66Q30 72 29 76', _B, 3.2)
T6['so3'] = (200, 188, _mini(_so3()))


def _so4():
    o = _limb('M138 158L134 172', '#3b4f7d', 14) + _limb('M166 156L174 170', '#3b4f7d', 14) + _shoes((132, 182), (178, 182)) + _belly(152, 130, 38, 34, '#2f8f86') + _head(150, 68, .6, 'olaf', 'happy', 'up', 'grin', True)
    for x, y, a in ((30, 104, -12), (76, 104, 10), (52, 92, 4), (38, 72, -18), (66, 70, 14)): o += _note1(x, y, 28, '#ffe27a', a)
    o += _p('M4 108L100 108L84 146L22 146Z', '#d9534a') + _s('M96 116L130 132M78 146L86 172', _I, 5) + _e(34, 160, 18, 18, _W, _I, 4) + _fe(34, 160, 4, 4, _I)
    return o + _limb('M136 114Q112 126 124 132', '#2f8f86', 12) + _hand(124, 131, SK['olaf'], 8)
T6['so4'] = (200, 188, _mini(_so4()))

# group D: two more breaks, wide
def _brk2():
    o = _floor(522, 314)
    o += _limb('M424 262Q408 280 412 296', '#3b4f7d', 17) + _limb('M458 262Q474 280 486 288', '#3b4f7d', 17) + _p('M402 312L396 298Q404 286 420 294L416 312Z', _DARK, _I, 2.4) + _p('M480 312L474 292Q486 280 500 290L494 312Z', _DARK, _I, 2.4)
    o += _belly(442, 222, 50, 48, '#2f8f86') + _p('M456 164Q480 156 488 172Q496 184 512 174L512 194Q492 202 480 188Q472 180 454 184Z', '#d8432f') + _head(436, 134, .76, 'olaf', 'open', 'up', '', True)
    o += _limb('M482 206Q508 222 496 244', '#2f8f86', 15) + _hand(494, 248, SK['olaf'], 9) + _limb('M402 206Q372 216 370 182', '#2f8f86', 15) + _g(-10, 366, 150, _r(346, 130, 40, 40, '#ffe27a', 2, _I, 2.8) + _s('M354 143L378 143M354 155L370 155', _I, 2.8)) + _hand(370, 178, SK['olaf'], 9)
    o += _s('M516 262L506 262M518 278L508 276M516 246L508 248', _B, 3) + _drops((398, 88))
    o += _torso(296, 210, 68, 102, '#5d7fa8') + _head(296, 160, .78, 'ron', 'wide', 'angry', 'o') + _limb('M268 230Q250 262 280 266', '#5d7fa8', 14) + _hand(284, 266, SK['ron'], 9) + _limb('M324 230Q346 226 318 194', '#5d7fa8', 14) + _limb('M314 190L307 174', SK['ron'], 6) + _hand(316, 192, SK['ron'], 9)
    o += _bub(258, 34, 84, 'ששש.', (302, 112), 24, 'b', 300)
    o += _p('M8 252Q8 236 24 236L252 240Q262 240 262 252L262 292L8 292Z', '#7fa7dd') + _s('M22 292L22 312M248 292L248 312', _I, 6) + _p('M10 226Q6 190 40 192Q92 188 98 208Q104 238 84 242Q34 250 10 226Z', '#eef3fb')
    o += _limb('M222 250L250 238', '#e8960c', 14) + _p('M244 250L246 214Q258 208 262 222L262 250Z', _DARK, _I, 2.4)
    o += _g(-24, 58, 190, _head(60, 186, .76, 'noa', 'closed', None, 'smile'))
    o += _p('M88 214Q124 192 168 206Q204 216 240 204L250 284Q204 300 164 288Q122 276 84 290Q92 252 88 214Z', '#fffdf2') + _p('M88 214Q124 192 168 206Q204 216 240 204L242 224Q204 236 168 226Q126 214 89 234Z', _R)
    o += _s('M89 254Q126 236 168 246Q206 256 245 244M87 272Q124 256 166 267Q206 278 247 264M118 218L114 279M144 219L142 281M170 227L170 289M196 231L199 292M220 229L226 290', '#8d98b3', 2.4)
    o += _s('M112 212L112 194M152 210L152 192M192 218L192 200M226 214L226 196', _I, 4) + _s('M124 240L134 250M134 239L125 251M150 240L160 250M160 240L151 251M178 246L188 256M188 246L179 257', _B, 3)
    return o + _t(92, 122, 'z', 24, '#5d6a86') + _t(112, 98, 'z', 30, '#5d6a86') + _t(136, 68, 'z', 38, '#5d6a86')
T6['brk2'] = (522, 328, _mini(_brk2()))


def _puff(x, y, k, m=False):
    """Two full cheeks: the breath is held."""
    L = _L(x, y, k, m); return L.e(-18, 22, 11, 10, '#f3a08c', 2.4) + L.e(30, 22, 9, 9, '#f3a08c', 2.4) + L.l('M3 27L13 27', 3.4)
def _cup(x, y, c, rot=0, k=1.0):
    L = _L(x, y, k); return _g(rot, x, y, L.f('M-22 -26L22 -26L17 0L-17 0Z', c) + L.l('M-22 -26L22 -26L17 0L-17 0ZM21 -21Q36 -22 34 -11Q31 -3 18 -6', 3))
def _brk3():
    o = _floor(522, 314)
    o += _torso(480, 226, 62, 86, '#2f8f86', True) + _head(478, 180, .72, 'dana', 'wide', 'worry', '', True) + _puff(478, 180, .72, True) + _limb('M450 248Q436 290 466 294', '#2f8f86', 13) + _hand(471, 294, SK['dana'], 8) + _tag(486, 258)
    o += _p('M338 262L420 262L428 312L330 312Z', '#c98d4a') + _torso(380, 172, 72, 90, '#ffffff', True) + _head(380, 128, .74, 'cook', 'side', 'worry', '', True) + _limb('M410 194Q434 226 412 238', '#ffffff', 14) + _hand(409, 238, SK['cook'], 9)
    for i, (x, y, a) in enumerate([(258, 262, 0), (262, 235, 3), (268, 208, 5), (270, 181, 1), (266, 154, -5), (259, 127, -8), (254, 100, -4), (256, 73, 4)]): o += _cup(x, y, ('#fff0c2', '#bfe6df', '#f7c3b2')[i % 3], a)
    o += _p('M196 262L330 262L330 274L196 274Z', '#e9c9a0') + _s('M210 274L210 312M316 274L316 312', _I, 5)
    o += _limb('M350 194Q316 160 288 52', '#ffffff', 14) + _cup(262, 42, '#ffd94f', 10) + _hand(290, 42, SK['cook'], 9)
    o += _s('M222 66Q212 74 216 86M222 118Q212 128 218 140M306 150Q316 160 310 174M308 196Q318 206 312 218', _R, 3.4)
    o += _torso(150, 214, 68, 98, '#5d7fa8') + _head(148, 166, .76, 'ron', 'wide', 'worry', '') + _puff(148, 166, .76) + _limb('M178 234Q212 236 226 204', '#5d7fa8', 14) + _hand(230, 198, SK['ron'], 9) + _limb('M122 234Q112 268 176 256', '#5d7fa8', 14) + _hand(182, 254, SK['ron'], 9) + _drops((104, 112), (194, 116))
    o += _belly(48, 262, 42, 50, '#2f8f86') + _head(50, 182, .7, 'olaf', 'wide', 'up', '') + _fe(33, 193, 8, 7, '#f3a08c') + _fe(74, 193, 7, 6, '#f3a08c') + _limb('M18 236Q6 268 40 270', '#2f8f86', 13) + _hand(45, 270, SK['olaf'], 9)
    return o
T6['brk3'] = (522, 328, _mini(_brk3()))

# group E: two cases from the press, told with neutral objects
def _her1():
    o = _f('M10 160Q115 148 220 160Q115 172 10 160Z', '#e3e8f2')
    o += _p('M70 48Q66 28 82 20L92 26Q82 34 84 48Z', '#4b9a56') + _p('M76 48C40 34 8 62 12 102C14 140 40 160 76 156C114 160 142 140 144 102C146 62 112 34 76 48Z', '#f08a2c') + _s('M56 52C38 76 38 128 56 154M98 52C116 76 116 128 98 154', '#b85a10', 3)
    o += _p('M44 84L62 84L53 98ZM88 84L106 84L97 98Z', _I) + _s('M54 122Q75 114 98 122', _I, 4)
    o += _s('M160 108Q160 60 189 60Q218 60 218 108', '#8a5a2b', 5) + _p('M152 108L226 108L214 158L164 158Z', '#e3bd82') + _p('M150 102L228 102L228 113L150 113Z', '#c98d4a') + _s('M160 126L220 126M163 142L217 142M176 114L180 157M202 114L198 157', '#a86703', 2.6)
    return o
T6['her1'] = (230, 170, _mini(_her1()))


def _her2():
    o = _p('M14 56L115 10L216 56L216 162L14 162Z', '#dfe5f0') + _s('M14 56L115 10L216 56', _I, 5) + _f('M34 58L196 58L196 162L34 162Z', '#3a4668')
    for x, y, w, h, c in ((38, 70, 36, 30, '#e3bd82'), (76, 64, 40, 36, '#d9a066'), (118, 72, 34, 28, '#e3bd82'), (154, 62, 38, 38, '#d9a066')): o += _r(x, y, w, h, c, 2, _I, 2.6) + _s(f'M{x + w / 2} {y}L{x + w / 2} {y + 12}', _I, 2.4)
    o += _p('M34 100L196 100L196 162L34 162Z', '#b9c1d2') + _s('M36 114L194 114M36 128L194 128M36 142L194 142', '#6b7690', 2.6) + _s('M107 134L107 126Q107 118 115 118Q123 118 123 126L123 134', _I, 4) + _r(101, 132, 28, 22, _O, 4)
    return o + _s('M4 164L226 164', _I, 4)
T6['her2'] = (230, 172, _mini(_her2()))


def _her3():
    o = _r(78, 8, 146, 112, '#fffdf2', 6, _I, 3.4) + _s('M94 22L94 106L212 106', _I, 3.4) + _s('M96 44L210 44M96 64L210 64M96 84L210 84', '#d3daE8'.lower(), 2)
    o += _s('M96 34L118 42L134 36L154 62L170 58L202 96', _R, 6) + _s('M202 78L203 97L184 94', _R, 6) + _s('M104 120L98 164M198 120L204 164', _I, 4)
    o += _torso(38, 126, 38, 38, '#8d98b3') + _g(-14, 38, 104, _head(38, 102, .46, 'boy', 'up', 'up', 'flat', skin='#e5b088', hair='#4a3a33')) + _r(52, 136, 18, 24, '#fffdf2', 2, _I, 2.4) + _hand(54, 150, '#e5b088', 5)
    return o
T6['her3'] = (230, 170, _mini(_her3()))


def _machine(x, slot=True):
    return _r(x, 74, 104, 88, '#aab4ca', 8) + _p(f'M{x + 14} 74L{x + 14} 54L{x + 34} 54L{x + 34} 74Z', '#8d98b3') + _r(x + 12, 88, 38, 26, '#dfeafd', 4, _I, 2.6) + _s(f'M{x + 17} 104L{x + 25} 98L{x + 33} 106L{x + 44} 96', _G, 3) + _e(x + 70, 100, 7, 7, '#ffd46b', _I, 2.4) + _e(x + 90, 100, 7, 7, '#dff5e6', _I, 2.4)
def _kni1():
    o = _r(14, 96, 202, 66, '#aab4ca', 9) + _p('M126 96Q126 76 154 76Q182 76 182 96Z', '#35b36a') + _press_hand(154, 72, .62, '#e5b088', '#6b7690')
    o += _s('M118 82L106 76M122 66L112 56M190 82L202 76', _O, 4) + _r(112, 112, 84, 36, _W, 5) + _t(154, 138, 'START', 22, '#1c8a4c') + _r(28, 112, 58, 36, '#dfeafd', 4, _I, 2.6) + _s('M34 134L46 124L58 136L78 122', _B, 3.4)
    return o + _p('M34 96L34 66L58 66L58 96Z', '#8d98b3') + _s('M46 58Q38 48 46 38Q54 28 46 18', '#8d98b3', 4)
T6['kni1'] = (230, 170, _mini(_kni1()))


def _kni2():
    o = _machine(120) + _p('M112 124L132 124L132 146L112 146Z', _I)
    for x, y, a in ((100, 128, -14), (76, 106, -34), (50, 92, 12), (24, 104, 34), (20, 134, 8)): o += _g(a, x, y, _r(x - 15, y - 9, 30, 18, '#fffdf2', 2, _I, 2.6) + _s(f'M{x - 8} {y}L{x + 8} {y}', '#8d98b3', 2.6))
    for x, y, a in ((34, 154, -6), (66, 152, 9), (98, 156, -4)): o += _g(a, x, y, _r(x - 17, y - 9, 34, 18, '#fffdf2', 2, _I, 2.6))
    return o + _s('M142 44Q134 36 142 28M156 46Q148 36 156 24M196 62L204 50M210 68L222 60', _R, 3.6)
T6['kni2'] = (230, 170, _mini(_kni2()))


def _kni3():
    o = _e(64, 62, 50, 50, '#fffdf2', _I, 4.4) + _s('M64 20L64 28M64 96L64 104M22 62L30 62M98 62L106 62', _I, 4) + _f('M64 62L64 26A36 36 0 1 1 28 62Z', '#ffd9cc') + _s('M64 62L68 40M64 62L31 62', _I, 5) + _fe(64, 62, 5, 5, _R)
    o += _s('M136 60Q136 18 174 18Q212 18 212 60', _I, 4) + _p('M130 60L218 60L206 128L142 128Z', '#9db8e8') + _e(174, 60, 44, 9, '#ffd46b') + _fe(148, 108, 8, 7, _I)
    for x, y in ((132, 114), (118, 132), (110, 152), (84, 156), (138, 156), (58, 158)): o += _e(x, y, 9, 8, '#ffc93c', '#a86703', 2.8)
    return o + _s('M130 98Q118 104 112 114', _B, 3)
T6['kni3'] = (230, 170, _mini(_kni3()))

# ---------------------------------------------------------------- the title slide: where did the fish go? The wall keeps the secret, the fish is drawn last.
def _plate(x, y, k=.76): L = _L(x, y, k); return L.p('M-44 0Q0 22 44 0Q30 16 0 16Q-30 16 -44 0Z', '#e6ebf5', 2.8) + L.e(0, 0, 44, 9, _W, 2.8)
def _cover():
    o = _floor(660, 437)
    # the three diners, right to left
    o += _torso(608, 260, 66, 62, '#f6c56b') + _head(608, 220, .82, 'boy', 'happy', 'up', '', True, skin='#b57f55', hair='#2c2a33')
    L = _L(608, 220, .82, True); o += L.e(-20, 22, 14, 13, '#c98f63', 2.4) + L.e(31, 22, 12, 12, '#c98f63', 2.4) + L.e(7, 31, 8, 6, '#7a1f1f', 2.4) + _s('M599 246Q591 268 599 296M605 246Q611 270 605 294', '#d9940a', 4.4)
    o += _torso(522, 260, 66, 62, '#c9b3ea') + _head(522, 220, .82, 'gran', 'down', 'worry', 'sad', skin='#f3cba4')
    o += _torso(436, 260, 66, 62, '#f3a88f') + _head(436, 220, .82, 'girl', 'wide', 'worry', 'shout', True, skin='#e5b088', hair='#b5532c')
    # table 4
    o += _p('M390 312L646 312L656 350L378 350Z', '#fbe9d8') + _p('M378 350L656 350L656 392Q633 404 610 392Q586 404 563 392Q540 404 517 392Q494 404 471 392Q448 404 425 392Q402 404 378 392Z', '#f6d3b5') + _s('M400 400L400 436M636 400L636 436', _I, 5)
    o += _pasta(608, 329, .9) + _limb('M580 286Q552 304 562 322', '#f6c56b', 13) + _hand(564, 326, '#b57f55', 8) + _limb('M632 286Q650 304 643 322', '#f6c56b', 13) + _hand(642, 326, '#b57f55', 8)
    o += _plate(524, 330) + _limb('M508 318L506 284Q506 264 522 265Q536 267 537 276', '#e6ebf5', 4) + _p('M525 280Q525 273 537 273Q549 273 549 280L550 306L545 306L544 291L540 291L539.5 308L534.5 308L534 291L530 291L529 306L524 306Z', '#e6ebf5', _I, 2.4) + _limb('M499 288Q482 304 502 318', '#c9b3ea', 13) + _hand(508, 319, '#f3cba4', 8)
    o += _plate(434, 331) + _limb('M412 288Q390 304 404 318', '#f3a88f', 13) + _hand(407, 320, '#e5b088', 8) + _p('M462 350L467 314L493 314L498 350Z', _W) + _t(480, 342, '4', 26, _R)
    o += _bub(424, 82, 160, 'הזמנתי דג!', (442, 168), 28, 'b', 460) + _s('M618 8L618 30', _I, 3.4) + _p('M588 56Q590 30 618 30Q646 30 648 56Z', _O)
    # Lidia
    o += _legs(388, 436, 318, 356) + _torso(336, 224, 100, 168, '#2f8f86', True) + _head(336, 176, .92, 'dana', 'down', 'one', 'wavy', True)
    o += _limb('M294 256Q256 222 292 142', '#2f8f86', 16) + _limb('M294 134L306 126', SK['dana'], 6) + _hand(293, 136, SK['dana'], 10)
    o += _tablet(296, 304, 74, 56, -6) + _g(-6, 333, 332, _s('M312 321L354 321M312 332L354 332M312 343L354 343', '#5d7fa8', 3.4)) + _limb('M378 256Q404 318 370 334', '#2f8f86', 16) + _hand(367, 336, SK['dana'], 10) + _tag(336, 263, 1.36) + _t(326, 90, '?', 62, _R)
    # the wall, the small closed door
    o += _r(212, 20, 40, 416, '#eadfd0', 3) + _s('M214 64L250 64M214 108L250 108M214 152L250 152M214 196L250 196M214 240L250 240M214 284L250 284M232 22L232 64M224 64L224 108M240 108L240 152M226 152L226 196M238 196L238 240M226 240L226 284M238 284L238 328', '#b9a58e', 2.4)
    o += _r(217, 330, 30, 106, '#8a5a2b', 3) + _s('M223 340L241 340L241 380L223 380ZM223 390L241 390L241 428L223 428Z', '#5a3722', 2.4) + _e(241, 385, 3, 3, '#ffd46b', _I, 2)
    # behind it: the kitchen side
    o += _s('M22 58L186 58M62 58L62 74M130 58L130 116', _I, 4) + _e(62, 98, 25, 24, '#8d98b3') + _p('M112 116L148 116Q148 138 130 138Q112 138 112 116Z', '#aab4ca')
    o += _s('M26 364L26 436M190 364L190 436', '#8a5a2b', 7) + _r(8, 351, 198, 13, '#c98d4a', 4)
    # the salad: a shrug, straight at us
    o += _limb('M20 334Q4 336 9 316', '#bfe6df', 6) + _limb('M92 334Q108 338 107 320', '#bfe6df', 6) + _p('M20 316Q16 294 36 296Q44 276 60 290Q78 278 82 298Q98 300 92 316Z', '#5fbf6a', '#1c6b34', 2.6) + _e(56, 292, 7, 7, '#e0443a', _I, 2.2) + _p('M14 316L98 316Q90 350 56 350Q22 350 14 316Z', '#bfe6df', _I, 2.8) + _hand(9, 312, '#bfe6df', 6.5) + _hand(107, 316, '#bfe6df', 6.5)
    o += _fe(44, 321, 9, 10, _W) + _fe(68, 321, 9, 10, _W) + _se(44, 321, 9, 10, _I, 2.4) + _se(68, 321, 9, 10, _I, 2.4) + _fe(44, 322, 4, 4.4, _I) + _fe(68, 322, 4, 4.4, _I) + _s('M47 341Q54 337 66 339', _I, 3) + _s('M33 307Q40 300 49 305M63 305Q72 300 79 307', _I, 3.4)
    # and the fish, last
    o += _p('M170 336Q188 338 193 326L209 312Q204 332 209 350L190 346Q176 352 164 346Z', '#2f6fd6') + _p('M124 226L120 192L138 206L150 178L163 204L183 194L180 226Z', '#2f6fd6') + _p('M112 268Q96 272 94 296Q106 298 116 288Z', '#2f6fd6')
    o += _p('M152 206C186 206 196 244 195 280C193 318 178 342 152 352C126 342 111 318 109 280C108 244 118 206 152 206Z', '#7fc0f2')
    o += _fe(136, 246, 14, 15, _W) + _fe(168, 246, 14, 15, _W) + _fe(140, 253, 5, 5.4, _I) + _fe(172, 253, 5, 5.4, _I) + _f('M122 245Q122 231 136 231Q150 231 150 245ZM154 245Q154 231 168 231Q182 231 182 245Z', '#5aa3dd') + _se(136, 246, 14, 15, _I, 2.8) + _se(168, 246, 14, 15, _I, 2.8) + _s('M122 245L150 245M154 245L182 245', _I, 2.8) + _s('M121 226L147 229M157 222Q168 211 179 219', _I, 4)
    o += _p('M132 277Q142 264 152 271Q162 264 172 277Q162 288 152 285Q142 288 132 277Z', '#f08aa0') + _s('M137 279Q152 272 167 279', _I, 2.8)
    o += _p('M152 300L132 289L132 312ZM152 300L172 289L172 312Z', '#d8432f') + _e(152, 300, 5, 5, '#d8432f')
    o += _limb('M140 348Q136 384 144 414', '#7fc0f2', 7) + _limb('M164 348Q160 376 122 384L112 402', '#7fc0f2', 7) + _p('M136 424L136 414Q146 408 152 414L168 420L168 425Z', _DARK, _I, 2.4) + _p('M118 402L108 396Q100 402 96 414L84 420L88 426L106 420Z', _DARK, _I, 2.4)
    o += _limb('M189 288Q208 328 152 326', '#7fc0f2', 11) + _p('M156 318Q142 314 134 322Q140 326 136 332Q146 336 157 333Z', '#2f6fd6', _I, 2.4) + _p('M165 313L179 313L179 338L165 338Z', _DARK, _I, 2.4) + _e(172, 325, 11, 11, _W, _I, 2.8) + _s('M172 325L172 318M172 325L177 328', _R, 2.8)
    return _re.sub(r'<ellipse class="f"[^>]*fill="none"/>', '', o)
T6['cover'] = (660, 450, _mini(_cover()))

for _k, (_w, _hh, _x) in T6.items():
    assert not any(c in _x for c in '\u2014\u2013\u05be\u2026'), _k


def _parcel(x, y, w, h, c, rot): return _g(rot, x + w / 2, y + h / 2, _r(x, y, w, h, c, 4) + _s(f'M{x + w / 2:.0f} {y + 2}L{x + w / 2:.0f} {y + h - 2}', '#8a5a2b', 3.4))


# one order tied together, against a tower that is not (the slide that ties part 1 to the plan)
def _both():
    o = _floor(538, 385)
    # right: Lidia, one tray, everything tied together
    o += _legs(356, 384, 404, 446) + _torso(425, 172, 108, 191, '#2f8f86', True) + _head(425, 118, 1.0, 'dana', 'happy', 'up', 'grin', True) + _tag(425, 205, 1.2)
    o += _r(394, 250, 62, 84, '#fffdf2', 3) + _t(425, 281, '1217', 22) + _pasta(385, 323, .85) + _salad(466, 310, .85)
    o += _p('M326 336L524 336L514 348L336 348Z', '#d9a066')
    o += _s('M425 248Q364 262 349 334M425 248Q488 258 501 334M353 320Q425 337 499 320', '#e0263c', 6)
    o += _p('M425 246Q398 224 390 238Q386 256 425 246ZM425 246Q452 224 460 238Q464 256 425 246Z', '#f0705a') + _e(425, 246, 6, 6, '#e0263c')
    o += _limb('M380 204Q322 246 333 336', '#2f8f86', 17) + _hand(333, 342, SK['dana'], 11) + _limb('M470 204Q528 246 517 336', '#2f8f86', 17) + _hand(517, 342, SK['dana'], 11)
    # between them: Noa and the fifteen days
    o += _torso(260, 298, 58, 86, '#e8960c') + _head(260, 260, .72, 'noa', 'up', None, 'flat', True) + _L(260, 260, .72, True).l('M12 -34Q26 -50 38 -33M-20 -28L4 -29', 4.4) + _limb('M236 318Q220 350 248 356', '#e8960c', 13) + _hand(252, 356, SK['noa'], 8)
    o += _limb('M284 318Q318 308 312 236', '#e8960c', 13) + _r(285, 158, 54, 58, _W, 4) + _f('M287 160L337 160L337 172L287 172Z', _R) + _t(312, 205, '15', 30) + _hand(312, 223, SK['noa'], 9)
    # left: Olaf and the tower
    o += _legs(340, 384, 78, 126) + _belly(102, 292, 62, 60, '#2f8f86') + _p('M72 212Q42 204 30 220Q20 234 10 224L4 244Q24 254 38 242Q48 232 70 236Z', '#d8432f') + _head(92, 178, .92, 'olaf', 'wide', 'up', 'grin')
    o += _limb('M140 262Q222 254 204 316', '#2f8f86', 16)
    for q in ((70, 298, 122, 44, '#f6c56b', 2), (92, 256, 102, 42, '#9db8e8', -3), (100, 214, 96, 42, '#f3a88f', 4), (138, 173, 88, 40, '#a5dccf', 8), (146, 132, 92, 40, '#f6c56b', -6), (166, 95, 74, 38, '#f3a88f', 9), (172, 62, 62, 34, '#9db8e8', -9)): o += _parcel(*q)
    o += _hand(200, 318, SK['olaf'], 10) + _limb('M50 272Q30 344 92 352', '#2f8f86', 16) + _hand(99, 351, SK['olaf'], 10)
    for x, y, a in ((86, 320, -8), (178, 278, 10), (124, 236, -12), (214, 150, 14)): o += _note1(x, y, 24, '#ffe27a', a)
    o += _parcel(252, 34, 52, 36, '#a5dccf', 24) + _note1(262, 112, 24, '#ffe27a', -20) + _s('M240 62Q242 50 250 42M288 86Q300 84 308 76', _B, 3.2) + _s('M248 142Q256 154 250 168M156 114Q148 102 154 90', _R, 3.4) + _drops((40, 138))
    return o + _bub(6, 28, 158, 'אני רוצה הכול!', (88, 124), 22, 'b', 74)
T6['both'] = (538, 400, _mini(_both()))

# ---------------------------------------------------------------- the last slide: the whole order arrives together, and the fish is the guest of honour
def _fin():
    o = _floor(650, 413)
    # table 4, the same three diners, all arms up
    for x, wh, c, sk, hr, ey in ((584, 'boy', '#f6c56b', '#b57f55', '#2c2a33', 'happy'), (498, 'gran', '#c9b3ea', '#f3cba4', None, 'happy'), (412, 'girl', '#f3a88f', '#e5b088', '#b5532c', 'wide')):
        m = wh != 'gran'
        for d in (1, -1): o += _limb(f'M{x + d * 22} 276Q{x + d * 37} 222 {x + d * 33} 162', c, 12) + _hand(x + d * 33, 154, sk, 8)
        o += _torso(x, 250, 60, 66, c) + _head(x, 216, .72, wh, ey, 'up', 'grin', m, skin=sk, hair=hr)
    o += _p('M374 312L622 312L636 350L360 350Z', '#fbe9d8') + _p('M360 350L636 350L636 384Q613 396 590 384Q567 396 544 384Q521 396 498 384Q475 396 452 384Q429 396 406 384Q383 396 360 384Z', '#f6d3b5') + _s('M382 392L382 412M614 392L614 412', _I, 5)
    o += _pasta(584, 330, .9) + _plate(500, 331) + _plate(412, 332) + _p('M438 350L443 314L471 314L476 350Z', _W) + _t(457, 342, '4', 27, _R)
    o += _s('M541 138L541 122M530 142L522 130M552 142L560 130M455 138L455 122M444 142L436 130M466 142L474 130', _O, 3.8) + _s('M590 8L590 30', _I, 3.4) + _p('M560 56Q562 30 590 30Q618 30 620 56Z', _O)
    # Lidia and the open door
    o += _r(138, 66, 112, 346, '#eadfd0', 3) + _s('M140 90L248 90M172 68L172 90M214 68L214 90M194 90L194 110', '#b9a58e', 2.4) + _p('M150 112L238 112L238 412L150 412Z', '#fff3cf')
    o += _p('M150 112L122 98L122 424L150 412Z', '#8a5a2b') + _s('M144 134L129 127L129 250L144 250ZM144 272L129 274L129 398L144 392Z', '#5a3722', 2.4)
    o += _legs(372, 412, 48, 86) + _torso(66, 214, 94, 162, '#2f8f86', True) + _head(66, 170, .86, 'dana', 'happy', 'up', 'grin')
    o += _limb('M25 248Q3 296 38 308', '#2f8f86', 15) + _hand(42, 308, SK['dana'], 9) + _limb('M106 248Q132 296 124 270', '#2f8f86', 15) + _hand(124, 262, SK['dana'], 9) + _tag(66, 258, 1.5)
    # the salad, waving
    S = _L(136, 14, 1)
    o += _limb(S.d('M44 348L40 386'), '#bfe6df', 6) + _limb(S.d('M68 348L76 386'), '#bfe6df', 6) + S.p('M32 388L44 386Q52 390 56 398L32 398ZM70 388L82 386Q90 390 94 398L70 398Z', _DARK, 2.4)
    o += _limb(S.d('M18 330Q0 318 10 288'), '#bfe6df', 6) + _limb(S.d('M94 332Q106 342 98 354'), '#bfe6df', 6)
    o += S.p('M20 316Q16 294 36 296Q44 276 60 290Q78 278 82 298Q98 300 92 316Z', '#5fbf6a', 2.6, '#1c6b34') + S.e(56, 291, 7, 7, '#e0443a', 2.2) + S.p('M14 316L98 316Q90 350 56 350Q22 350 14 316Z', '#bfe6df', 2.8) + S.e(10, 283, 6.5, 6.5, '#bfe6df', 2.6) + S.e(97, 357, 6, 6, '#bfe6df', 2.6)
    o += S.fe(44, 319, 9, 10, _W) + S.fe(68, 319, 9, 10, _W) + _se(180, 333, 9, 10, _I, 2.4) + _se(204, 333, 9, 10, _I, 2.4) + S.fe(47, 320, 4, 4.4, _I) + S.fe(71, 320, 4, 4.4, _I) + S.l('M45 335Q56 347 67 335M34 303Q42 296 50 302M62 302Q70 296 78 303', 3.2) + _s('M134 288Q130 296 132 306M158 288Q164 294 164 302', _G, 3)
    # the fish, last
    F = _L(156, 18, 1)
    o += _limb(F.d('M140 344L130 384'), '#7fc0f2', 7) + _limb(F.d('M164 344Q180 364 180 384'), '#7fc0f2', 7) + F.p('M124 384L136 384Q148 388 154 394L124 394ZM174 384L186 384Q198 388 204 394L174 394Z', _DARK, 2.4)
    b = F.p('M136 336Q118 338 113 326L99 314Q104 332 97 348L116 346Q130 352 142 346Z', '#2f6fd6') + F.p('M124 226L120 192L138 206L150 178L163 204L183 194L180 226Z', '#2f6fd6')
    b += F.p('M152 206C188 206 202 248 200 286C197 322 178 342 152 352C126 342 111 318 109 280C108 244 118 206 152 206Z', '#7fc0f2') + F.f('M154 318C172 318 184 312 192 304C188 326 172 342 152 347C138 341 128 330 122 316C132 318 142 318 154 318Z', '#d3ebfc')
    b += F.fe(136, 246, 14, 15, _W) + F.fe(168, 246, 14, 15, _W) + F.fe(141, 248, 5.4, 6, _I) + F.fe(173, 248, 5.4, 6, _I) + F.f('M123 240Q126 231 136 231Q146 231 149 240ZM155 240Q158 231 168 231Q178 231 181 240Z', '#5aa3dd') + _se(292, 264, 14, 15, _I, 2.8) + _se(324, 264, 14, 15, _I, 2.8) + F.l('M123 240L149 240M155 240L181 240M122 225Q134 215 147 223M157 223Q170 214 181 223', 3.4)
    b += F.p('M130 272Q142 267 152 272Q162 267 174 272Q168 293 152 292Q136 293 130 272Z', '#f08aa0') + F.l('M135 276Q152 288 169 276', 2.8) + F.p('M152 305L130 293L130 318ZM152 305L174 293L174 318Z', '#d8432f') + F.e(152, 305, 5.4, 5.4, '#d8432f')
    b += _limb(F.d('M113 292Q88 314 116 332'), '#7fc0f2', 11) + F.p('M112 325Q124 320 134 328Q128 332 132 339Q120 344 110 338Z', '#2f6fd6', 2.4)
    b += _limb(F.d('M194 288Q222 272 212 236'), '#7fc0f2', 11) + F.p('M206 240Q196 224 202 206Q208 212 212 204Q218 212 226 208Q228 226 218 240Z', '#2f6fd6', 2.4) + F.e(214, 252, 8.5, 8.5, _W, 2.6) + F.l('M214 252L214 247M214 252L218 254', 2.4, _R)
    o += _g(-6, 308, 392, b) + _s('M338 206Q331 211 329 220', _B, 3.2)
    return _re.sub(r'<ellipse class="f"[^>]*fill="none"/>', '', o + _bub(256, 76, 158, 'קראתם לי?', (298, 190), 28, 'b', 300))
T6['fin'] = (650, 428, _mini(_fin()))

for _k, (_w, _hh, _x) in T6.items():
    assert not any(c in _x for c in '\u2014\u2013\u05be\u2026'), _k
