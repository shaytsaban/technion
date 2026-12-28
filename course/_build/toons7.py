# Meeting 7: original pencil cartoons, in the hand of toons6.py (exec'd into the same names after it). The joke is always the idea of the slide.
# New in the cast: the fish (it became the hero at the end of meeting 6), the delivery rider, the servers, the balancer.
_SLIM = True; _MINI = True


def _fish(x, y, k=1.0, mood='calm', legs=True, ghost=False):
    """The fish, facing us. x, y = the middle of its body, about 175 k high. mood: calm, scared, cool, tired, happy."""
    L = _L(x - 152 * k, y - 266 * k, k); c, d = ('#eef4fb', '#d5e2f2') if ghost else ('#7fc0f2', '#2f6fd6'); o = ''; ink = '#7d93b8' if ghost else _I
    if legs: o += _limb(L.d('M140 344L138 386'), c, 7 * k + 1) + _limb(L.d('M164 344L166 386'), c, 7 * k + 1) + L.p('M122 392L122 384Q134 378 142 384L146 392Z', _DARK, 2.2) + L.p('M160 392L160 384Q172 378 180 384L184 392Z', _DARK, 2.2)
    o += L.p('M170 336Q188 338 193 326L209 312Q204 332 209 350L190 346Q176 352 164 346Z', d, 2.8, ink) + L.p('M124 226L120 192L138 206L150 178L163 204L183 194L180 226Z', d, 2.8, ink)
    o += L.p('M152 206C186 206 196 244 195 280C193 318 178 342 152 352C126 342 111 318 109 280C108 244 118 206 152 206Z', c, 3, ink)
    if mood == 'cool': o += L.p('M116 238L188 238L186 252Q184 264 170 264Q158 264 154 248L150 248Q146 264 134 264Q120 264 118 252Z', _I, 2.4) + L.l('M124 243L134 243M162 243L172 243', 2, '#8fb4e8')
    elif mood in ('tired', 'happy'):
        u = 10 if mood == 'tired' else -10
        o += L.l(f'M122 248Q136 {248 + u} 149 248M155 248Q168 {248 + u} 182 248', 3.4, ink)
    else:
        r = (15, 18) if mood == 'scared' else (14, 15)
        for a in (136, 168): o += L.e(a, 246, *r, _W, 2.6, ink) + L.fe(a + 1, 248, 4 if mood == 'scared' else 5, 4.6, ink)
        o += L.l('M119 222Q132 212 146 220M158 220Q172 212 185 222' if mood == 'calm' else 'M120 226Q130 214 146 214M158 214Q174 214 184 226', 3.4, ink)
    if mood == 'scared': o += L.p('M134 276Q152 266 170 276Q174 296 152 297Q130 296 134 276Z', '#7a1f1f', 2.6)
    elif mood in ('happy', 'cool'): o += L.p('M130 272Q142 267 152 272Q162 267 174 272Q168 293 152 292Q136 293 130 272Z', '#f08aa0', 2.6) + L.l('M135 276Q152 288 169 276', 2.4)
    else: o += L.p('M132 277Q142 264 152 271Q162 264 172 277Q162 288 152 285Q142 288 132 277Z', '#f7c9d2' if ghost else '#f08aa0', 2.6, ink) + L.l('M137 279Q152 272 167 279', 2.2, ink)
    if not ghost: o += L.p('M152 308L132 297L132 320ZM152 308L172 297L172 320Z', '#d8432f', 2.6) + L.e(152, 308, 5, 5, '#d8432f', 2.4)
    return o


def _arm(d, x, y, c='#7fc0f2', w=10): return _limb(d, c, w) + _e(x, y, w * .72, w * .72, c, _I, 2.4)


def _rider(x, y, k, eyes='happy', brow='up', mouth='grin', m=False):
    L = _L(x, y, k, m)
    return _head(x, y, k, 'boy', eyes, brow, mouth, m, skin='#d9a27a') + L.p('M-50 -8C-54 -54 -22 -72 4 -68C40 -68 54 -38 49 -10Q0 -26 -50 -8Z', '#f07f2e') + L.l('M-20 -64Q-26 -40 -22 -18M22 -64Q30 -42 26 -18', 2.4)


def _phone(x, y, a=0, c=_I, k=1.0): return _g(a, x, y, _r(round(x - 12 * k, 1), round(y - 21 * k, 1), 24 * k, 42 * k, c, 5) + _f(f'M{x - 8 * k:.1f} {y - 15 * k:.1f}L{x + 8 * k:.1f} {y - 15 * k:.1f}L{x + 8 * k:.1f} {y + 13 * k:.1f}L{x - 8 * k:.1f} {y + 13 * k:.1f}Z', '#bfe3ff'))
def _board(x, y, w, h, *lines):
    return _r(x, y, w, h, '#2c4a44', 5, '#8a5a2b', 6) + ''.join(_t(x + w / 2, y + 12 + (i + 1) * (h - 16) / len(lines) - (h / len(lines) - 26) / 2 - 6, t, z, c) for i, (t, z, c) in enumerate(lines))


def _server(x, y, k=1.0, eyes='open', mouth='smile', no='', c='#dfe6f5'):
    """A tall server with a face. x = its middle, y = its top; 78 k wide, 124 k high."""
    L = _L(x, y, k); o = _r(round(x - 39 * k, 1), y, round(78 * k, 1), round(124 * k, 1), c, 8)
    o += L.l('M-28 74L28 74M-28 90L28 90M-28 106L28 106', 2.6, '#8d98b3') + ''.join(L.fe(24, a, 3.4, 3.4, b) for a, b in ((82, _G), (98, _G)))
    if eyes == 'happy': o += L.l('M-24 28Q-15 16 -6 28M6 28Q15 16 24 28', 3)
    elif eyes == 'closed': o += L.l('M-24 24Q-15 34 -6 24M6 24Q15 34 24 24', 3)
    else: o += ''.join(L.e(a, 26, 9, 10, _W, 2.4) + L.fe(a + (3 if eyes != 'side' else -4), 27, 4, 4.4, _I) for a in (-15, 15))
    o += {'smile': L.l('M-12 46Q0 57 12 46', 3), 'grin': L.p('M-15 43Q0 47 15 43Q12 61 0 61Q-12 61 -15 43Z', '#7a1f1f', 2.4), 'o': L.e(0, 50, 5, 6, '#7a1f1f', 2.4), 'flat': L.l('M-10 50L10 49', 3)}[mouth]
    return o + (_t(x, round(y + 121 * k, 1), no, 17) if no else '')


def _flame(x, y, k=1.0):
    L = _L(x, y, k); return L.p('M0 0C-26 -2 -28 -30 -14 -44C-14 -32 -6 -30 -4 -36C-8 -54 4 -66 12 -76C10 -56 28 -48 26 -24C25 -8 14 0 0 0Z', '#ffb02e', 2.6, '#c4421f') + L.f('M2 -3C-10 -4 -12 -18 -4 -26C0 -18 6 -20 6 -30C16 -20 16 -4 2 -3Z', '#ff6b4a')


# ---------------------------------------------------------------- the title: one fish, three fingers
def _cover7():
    o = _floor(660, 437)
    o += _s('M330 6L330 40', _I, 3.4) + _p('M282 82Q286 40 330 40Q374 40 378 82Z', _O) + _f('M282 84L378 84L470 330L190 330Z', '#fff3cf')
    # Lidia, right
    o += _legs(388, 436, 560, 598) + _torso(580, 214, 104, 178, '#2f8f86', True) + _head(576, 164, .96, 'dana', 'wide', 'angry', 'shout', True) + _tag(568, 262, 1.24)
    # the rider, left
    o += _legs(380, 436, 62, 98) + _torso(80, 222, 98, 164, '#f07f2e') + _rider(84, 172, .94)
    o += _r(44, 256, 78, 28, _W, 5, _I, 2.6) + _t(83, 276, 'משלוחים', 18, _R)
    # a guest behind the counter
    o += _torso(214, 236, 76, 100, '#f3a88f') + _head(214, 192, .78, 'girl', 'wide', 'up', 'o', False, skin='#e5b088', hair='#b5532c')
    # the counter
    o += _p('M150 332L510 332L522 352L138 352Z', '#e9c9a0') + _p('M150 352L510 352L510 436L150 436Z', '#c98d4a') + _s('M240 354L240 434M330 354L330 434M420 354L420 434', '#8a5a2b', 2.6)
    # the plate and the fish
    o += _p('M252 322Q330 344 408 322Q396 340 330 340Q264 340 252 322Z', '#e6ebf5') + _e(330, 322, 80, 11, _W)
    o += _fish(330, 238, 1.0, 'scared', False)
    o += _arm('M290 262Q262 246 276 206', 277, 200) + _arm('M370 262Q398 246 384 206', 383, 200) + _drops((262, 150), (398, 146), (424, 196))
    # three arms, three phones, one target
    o += _limb('M534 246Q470 256 452 286', '#2f8f86', 17) + _limb('M446 292L418 296', SK['dana'], 9) + _hand(448, 291, SK['dana'], 11)
    o += _limb('M124 250Q170 262 208 284', '#f07f2e', 17) + _limb('M216 288L242 292', '#d9a27a', 9) + _hand(212, 287, '#d9a27a', 11)
    o += _limb('M246 262Q262 270 268 282', '#f3a88f', 13) + _limb('M272 284L286 290', '#e5b088', 8) + _hand(270, 285, '#e5b088', 8)
    o += _limb('M618 252Q640 306 616 322', '#2f8f86', 17) + _tablet(576, 296, 62, 46, -8) + _hand(616, 326, SK['dana'], 10)
    o += _bub(236, 92, 190, 'אני רק אחד!', (328, 164), 30, 'b', 330)
    return o
T6['cover7'] = (660, 450, _mini(_cover7()))


# opener 1: the board says twelve
def _o71():
    o = _floor(504, 312)
    o += _board(18, 40, 138, 104, ('דגים', 26, _W), ('12', 40, '#ffd84d'))
    o += _torso(92, 214, 72, 98, '#2f8f86', True) + _head(92, 184, .7, 'dana', 'side', 'one', 'wavy') + _tag(92, 256, 1.05) + _limb('M124 236Q152 214 142 162', '#2f8f86', 13) + _hand(141, 156, SK['dana'], 9)
    o += _r(330, 40, 158, 270, '#dff0fb', 8) + _r(344, 54, 130, 160, '#f4fbff', 4, '#4aa3d8', 2.4) + _s('M344 108L474 108', '#4aa3d8', 3) + _r(344, 226, 130, 70, '#f4fbff', 4, '#4aa3d8', 2.4) + _p('M330 40L286 22L286 326L330 310Z', '#a9d3ee')
    o += _fish(410, 164, .5, 'scared') + _s('M372 142L364 136M370 160L360 160M448 142L456 136M450 160L460 160', _B, 3) + _t(438, 98, '1', 34, _R)
    o += _torso(222, 202, 78, 110, _W, True) + _head(222, 156, .78, 'cook', 'wide', 'up', '', False) + _limb('M254 226Q280 236 290 206', _W, 15) + _hand(290, 200, SK['cook'], 9)
    o += _limb('M192 226Q176 262 206 262', _W, 15) + _hand(210, 262, SK['cook'], 9)
    return o + _bub(196, 8, 134, 'ואיפה השאר?', (236, 72), 21, 'b', 246)
T6['o71'] = (504, 328, _mini(_o71()))


# opener 2: a fish that was sold and does not exist
def _o72():
    o = _floor(504, 312)
    o += _torso(420, 200, 78, 112, '#2f8f86', True) + _head(420, 152, .82, 'dana', 'closed', 'up', 'grin', True) + _tag(424, 246, 1.15)
    o += _p('M36 252L286 252L298 282L24 282Z', '#fbe9d8') + _s('M54 284L54 312M268 284L268 312', _I, 5)
    o += _torso(92, 196, 74, 56, '#9db8e8') + _head(92, 148, .82, 'gran', 'wide', 'worry', 'flat', skin='#f3cba4')
    o += _limb('M62 218Q44 246 64 250', '#9db8e8', 13) + _fork(70, 218, 1.0) + _hand(70, 246, '#f3cba4', 8)
    o += _p('M168 250Q216 266 264 250Q256 262 216 262Q176 262 168 250Z', '#e6ebf5') + _e(216, 250, 48, 8, _W)
    o += _fish(216, 180, .74, 'calm', False, True) + _s('M160 138Q152 132 156 122M276 138Q284 130 280 120M160 200Q150 204 146 198M274 206Q284 210 290 204', '#7d93b8', 2.6)
    o += _limb('M386 226Q330 244 290 250', '#2f8f86', 15) + _hand(284, 250, SK['dana'], 9) + _limb('M454 226Q474 262 448 274', '#2f8f86', 15) + _hand(444, 275, SK['dana'], 9)
    o += _bub(28, 24, 150, 'הוא קצת שקוף.', (100, 100), 21, 'b', 96) + _bub(254, 14, 176, 'במערכת הוא קיים.', (396, 104), 21, 'b', 392)
    return o
T6['o72'] = (504, 328, _mini(_o72()))


# opener 3: three signs, one forgotten
def _o73():
    o = _floor(504, 312)
    for x, w, p, c in ((436, 'טאבלט', '99', '#2f8f86'), (300, 'אתר', '99', _B), (92, 'משלוחים', '89', '#f07f2e')):
        o += _s(f'M{x} 151L{x} 310', '#8a5a2b', 8) + _r(x - 54, 62, 108, 88, _W, 8) + _f(f'M{x - 52} 70Q{x - 52} 64 {x - 46} 64L{x + 46} 64Q{x + 52} 64 {x + 52} 70L{x + 52} 90L{x - 52} 90Z', c) + _t(x, 84, w, 20, _W) + _t(x, 136, p, 42, _R if p == '89' else _I)
    o += _torso(368, 236, 66, 76, '#5d7fa8') + _head(368, 196, .68, 'ron', 'tired', 'worry', 'wavy', True) + _limb('M392 256Q420 246 420 204', '#5d7fa8', 13) + _s('M416 202L406 176', '#8a5a2b', 6) + _p('M396 164L412 160L416 178L402 182Z', _O, _I, 2.4) + _hand(420, 200, SK['ron'], 8)
    o += _limb('M344 256Q326 272 340 280', '#5d7fa8', 13) + _p('M324 276L356 276L352 306L328 306Z', '#c9d3ea') + _e(340, 276, 16, 5, _O, _I, 2.4) + _drops((330, 160))
    o += _torso(182, 224, 66, 88, '#f07f2e') + _rider(182, 182, .7, 'happy', 'one', 'smirk', True) + _limb('M156 244Q138 226 138 190', '#f07f2e', 13) + _hand(138, 184, '#d9a27a', 8)
    return o + _bub(120, 6, 152, 'אצלי זה עוד 89.', (186, 126), 21, 'b', 192)
T6['o73'] = (504, 328, _mini(_o73()))


# opener 4: a load balancer with a favourite
def _o74():
    o = _floor(504, 312)
    o += _legs(262, 310, 418, 454) + _belly(436, 226, 54, 50, '#2f8f86') + _head(434, 138, .8, 'olaf', 'happy', 'up', 'grin', True) + _limb('M392 214Q350 206 322 176', '#2f8f86', 16) + _limb('M316 170L298 160', SK['olaf'], 7) + _hand(318, 171, SK['olaf'], 10) + _limb('M480 216Q498 248 480 258', '#2f8f86', 16) + _r(462, 244, 34, 44, '#fffdf2', 3, _I, 2.6) + _hand(476, 262, SK['olaf'], 9)
    o += _torso(236, 208, 78, 104, '#2f8f86', True) + _head(236, 166, .8, 'dana', 'wide', 'worry', 'shout', True) + _tag(236, 256, 1.12)
    for d in (1, -1):
        o += _limb(f'M{236 + d * 32} 232Q{236 + d * 76} 228 {236 + d * 72} 176', '#2f8f86', 14) + _hand(236 + d * 72, 170, SK['dana'], 9)
        for i in range(4): o += _plate(236 + d * 72, 158 - i * 19, .6)
    o += _plate(236, 108, .62) + _pasta(236, 98, .5, False) + _drops((196, 128), (280, 132))
    o += _p('M20 252L104 252L112 310L12 310Z', '#c98d4a') + _torso(62, 196, 66, 58, '#5d7fa8', True) + _head(62, 152, .74, 'old', 'closed', 'up', 'whistle') + _limb('M34 216Q24 246 52 240', '#5d7fa8', 13) + _limb('M90 216Q104 240 78 236', '#5d7fa8', 13) + _s('M58 230L86 218', '#8d98b3', 4) + _hand(52, 238, SK['ron'], 8) + _hand(80, 234, SK['ron'], 8)
    return o + _bub(300, 8, 200, ['כולם ללידיה.', 'היא הכי טובה.'], (420, 94), 22, 'b', 420)
T6['o74'] = (504, 328, _mini(_o74()))


# opener 5: five days, a cart for eight
def _o75():
    o = _floor(504, 312)
    o += _torso(94, 206, 76, 106, '#e8960c') + _head(94, 158, .8, 'noa', 'open', 'one', 'flat') + _limb('M66 232Q50 262 78 262', '#e8960c', 14) + _limb('M124 230Q160 222 170 188', '#e8960c', 14)
    for i in range(5): o += _e(150 + i * 13, 176 - abs(i - 2) * -5, 14, 14, '#ffd84d', '#a86703', 2.6)
    o += _t(202, 192, '5', 19, '#7a4a00') + _hand(172, 192, SK['noa'], 9) + _hand(80, 262, SK['noa'], 8)
    o += _s('M262 196L292 196L318 268L450 268', _I, 5) + _p('M296 208L468 208L450 254L312 254Z', '#eef1f8') + _s('M326 210L334 252M362 210L364 252M398 210L396 252M434 210L426 252', '#8d98b3', 2.6) + _e(334, 294, 12, 12, _DARK) + _e(434, 294, 12, 12, _DARK)
    o += _g(-8, 330, 180, _r(300, 158, 62, 48, '#9db8e8', 4) + _t(331, 188, 'טריגר', 17)) + _g(6, 392, 176, _r(356, 144, 80, 62, '#f6c56b', 4) + _t(399, 178, 'פרוצדורה', 14.5)) + _g(12, 448, 180, _r(420, 164, 52, 42, '#a5dccf', 4) + _t(446, 190, 'כלל', 17)) + _g(-4, 380, 118, _r(316, 98, 130, 44, '#f3a88f', 4) + _t(381, 126, 'שלושה שרתים', 18))
    o += _torso(250, 206, 62, 106, '#5d7fa8') + _head(250, 164, .7, 'ron', 'happy', 'up', 'grin', True) + _limb('M272 230Q288 222 276 202', '#5d7fa8', 13) + _hand(275, 198, SK['ron'], 8)
    return o + _bub(20, 14, 208, 'יש לך חמישה ימים.', (104, 106), 22, 'b', 104)
T6['o75'] = (504, 328, _mini(_o75()))


# opener 6: the specification, on a napkin
def _o76():
    o = _floor(504, 312)
    o += _legs(262, 310, 402, 440) + _belly(422, 222, 56, 52, '#2f8f86') + _head(420, 132, .82, 'olaf', 'happy', 'up', 'grin', True) + _limb('M378 206Q330 222 306 196', '#2f8f86', 16)
    o += _g(-6, 252, 176, _p('M196 128L304 128L308 140L300 150L308 162L302 174L308 188L300 200L306 222L198 222L190 208L198 194L190 180L198 166L192 152Z', '#fffdf2', _I, 2.8) + _t(248, 166, 'שהמלאי', 21) + _t(247, 194, 'יהיה בסדר', 21)) + _hand(312, 194, SK['olaf'], 10)
    o += _torso(92, 208, 74, 104, '#5d7fa8') + _head(92, 162, .8, 'ron', 'wide', 'worry', 'flat') + _limb('M122 232Q160 234 184 208', '#5d7fa8', 14) + _hand(190, 206, SK['ron'], 9) + _limb('M62 232Q50 264 74 262', '#5d7fa8', 14) + _r(60, 252, 46, 36, '#dfe6f5', 5, _I, 2.6) + _hand(78, 262, SK['ron'], 8)
    return o + _bub(14, 12, 224, 'מתי? לכמה? ומי בודק?', (100, 108), 21, 'b', 100) + _bub(330, 8, 164, 'הכול כתוב!', (416, 74), 21, 'b', 416)
T6['o76'] = (504, 328, _mini(_o76()))


# the light in the fridge
def _light():
    o = _r(52, 24, 190, 278, '#dff0fb', 10) + _r(68, 40, 158, 246, '#fff6cf', 5, '#4aa3d8', 2.6) + _s('M68 104L226 104M68 236L226 236', '#4aa3d8', 3)
    o += _e(147, 58, 13, 13, '#ffd94f', '#a86703', 2.6) + _s('M147 78L147 90M124 70L114 78M170 70L180 78M128 50L116 46M166 50L178 46', _O, 3.4)
    o += _fish(147, 178, .62, 'scared', False) + _p('M118 154Q147 144 176 154L174 164Q147 156 120 164Z', '#3b4f7d', _I, 2.4)
    o += _salad(98, 268, .46) + _pasta(188, 272, .42)
    o += _p('M242 24L300 44L300 322L242 302Z', '#a9d3ee') + _limb('M340 214Q318 200 306 196', _W, 15) + _hand(302, 194, SK['cook'], 9) + _torso(372, 196, 70, 122, _W, True) + _head(372, 150, .74, 'cook', 'open', 'one', '', True)
    return o + _bub(4, 98, 0 + 104, 'שוב אור?!', (126, 170), 19, 'b', 84)
T6['light'] = (432, 330, _mini(_light()))


# a temporary fix, one year later
def _temp():
    o = _floor(420, 306)
    o += _board(140, 34, 150, 116, ('דגים', 25, _W), ('10', 44, '#ffd84d'))
    o += _torso(72, 196, 72, 110, '#2f8f86') + _head(72, 148, .78, 'boy', 'happy', 'up', 'smile') + _limb('M102 220Q138 206 154 162', '#2f8f86', 14) + _r(142, 138, 36, 20, '#e9c9a0', 4, _I, 2.4) + _hand(156, 158, '#f0c6a2', 8) + _r(38, 240, 68, 26, _W, 4, _I, 2.4) + _t(72, 259, 'stock_down', 11.5)
    o += _torso(356, 200, 72, 106, '#b9a58e') + _head(356, 152, .78, 'old', 'tired', 'worry', 'flat', True) + _limb('M326 224Q290 210 278 162', '#b9a58e', 14) + _r(256, 138, 36, 20, '#e9c9a0', 4, _I, 2.4) + _hand(278, 158, SK['ron'], 8) + _r(320, 244, 72, 26, '#ffe27a', 4, _I, 2.4) + _t(356, 263, 'temp_fix_2', 12)
    o += _s('M388 196L410 170M392 206L412 196M396 186L404 200', '#9aa5bd', 1.8)
    return o + _bub(296, 24, 122, ['אני זמני.', 'עד אחרי החג.'], (352, 112), 18, 'b', 350)
T6['temp'] = (420, 320, _mini(_temp()))


# two triggers that wake each other
def _loop7():
    o = _floor(420, 271)
    o += _prog(92, 118, 1.0, 'open', 'o', 22) + _prog(328, 118, 1.0, 'open', 'o', 22)
    o = o.replace('התוכנית', 'טריגר א', 1).replace('התוכנית', 'טריגר ב', 1)
    o += _s('M150 128Q210 86 266 126M254 112L268 128L248 132', _R, 5) + _s('M268 196Q210 240 154 200M166 214L152 198L172 194', _B, 5)
    o += _bub(12, 20, 142, 'עדכנתי!', (92, 112), 22, 'b', 86) + _bub(256, 20, 150, 'אז גם אני!', (328, 112), 22, 'b', 332)
    return o + _t(210, 172, 'ושוב, ושוב', 22, _R)
T6['loop7'] = (420, 284, _mini(_loop7()))


# sixty nine instead of ninety six
def _p69():
    o = _floor(430, 306)
    o += _board(150, 26, 140, 130, ('דג היום', 25, _W), ('69', 56, '#ffd84d'))
    o += _legs(262, 304, 336, 370) + _belly(354, 226, 50, 46, '#2f8f86') + _head(354, 146, .74, 'olaf', 'side', 'up', 'flat', True) + _limb('M316 212Q300 190 292 140', '#2f8f86', 15) + _s('M296 138L284 116', _R, 7) + _hand(293, 142, SK['olaf'], 9) + _limb('M394 216Q412 244 392 256', '#2f8f86', 15) + _hand(388, 256, SK['olaf'], 9)
    for x, w, c, h, sk in ((36, 'boy', '#f6c56b', '#2c2a33', '#b57f55'), (92, 'girl', '#f3a88f', '#b5532c', '#e5b088'), (146, 'gran', '#c9b3ea', None, '#f3cba4')): o += _torso(x, 240, 50, 66, c) + _head(x, 206, .58, w, 'happy', 'up', 'grin', skin=sk, hair=h)
    return o + _bub(292, 14, 134, 'זה לא אני.', (350, 90), 21, 'b', 352)
T6['p69'] = (430, 320, _mini(_p69()))


# the order waits until the letter arrives
def _snail():
    o = _floor(420, 306)
    o += _p('M28 236L196 236L206 262L18 262Z', '#fbe9d8') + _s('M42 264L42 306M182 264L182 306', _I, 4.4) + _torso(108, 188, 66, 50, '#f3a88f') + _head(108, 146, .76, 'girl', 'tired', 'flat', 'sad', skin='#e5b088', hair='#b5532c') + _limb('M82 208Q66 232 86 236', '#f3a88f', 12) + _limb('M136 208Q152 230 134 236', '#f3a88f', 12) + _hand(88, 235, '#e5b088', 7.5) + _hand(132, 235, '#e5b088', 7.5)
    o += _s('M36 146L74 118M36 146L62 154M48 137L58 152M178 236L196 214M196 236L196 214L206 226', '#9aa5bd', 1.8)
    S = _L(318, 268, 1.0); o += S.p('M-84 34C-76 18 -50 12 -20 12L40 12C62 12 70 -4 70 -22Q84 -24 88 -8C90 20 74 34 48 34Z', '#cfe39a', 3) + S.e(-6, -14, 40, 38, '#d99a6c') + S.l('M-6 -14C2 -22 12 -12 6 -2C-4 12 -28 2 -26 -18C-24 -40 8 -44 20 -26', 3) + S.l('M72 -22L66 -44M82 -22L88 -44', 3) + S.e(66, -47, 5, 5, _W, 2.4) + S.e(88, -47, 5, 5, _W, 2.4)
    o += _g(-6, 312, 196, _r(276, 176, 74, 46, '#fffdf2', 3) + _s('M278 178L313 204L348 178', _I, 2.6))
    return o + _bub(8, 12, 280, 'אני עוד מחכה שהמייל יישלח.', (112, 92), 20, 'b', 112)
T6['snail'] = (420, 320, _mini(_snail()))


# the window: order, do not enter
def _hatch():
    o = _r(6, 20, 250, 284, '#f0e4d2', 5) + _r(34, 74, 194, 118, '#fff6e0', 4) + _s('M34 192L228 192', '#8a5a2b', 10)
    o += _torso(96, 156, 56, 34, _W) + _head(96, 128, .56, 'cook', 'open', 'one', '') + _fish(182, 142, .5, 'cool', False)
    o += _r(66, 28, 130, 34, _R, 6) + _t(131, 52, 'לא נכנסים', 22, _W)
    o += _torso(344, 210, 78, 104, '#f07f2e') + _rider(344, 164, .8, 'side', 'up', 'smile', True) + _limb('M312 236Q270 236 246 200', '#f07f2e', 15) + _slip(236, 194) + _hand(245, 197, '#d9a27a', 9) + _limb('M376 236Q396 262 374 272', '#f07f2e', 15) + _hand(370, 272, '#d9a27a', 9)
    return o + _bub(262, 22, 154, ['רק להציץ', 'במחירים?'], (346, 104), 21, 'b', 346)
T6['hatch'] = (420, 320, _mini(_hatch()))


# which of them is running now?
def _final():
    o = _floor(430, 306)
    for i, (t, a, c) in enumerate((('add_dish.sql', 2, '#dfe9ff'), ('add_dish_new.sql', -3, '#fff0d2'), ('add_dish_new2.sql', 3, '#dff5e6'), ('final.sql', -2, '#ffe3dd'), ('final_FINAL.sql', 4, '#fffdf2'))): o += _g(a, 214, 268 - i * 38, _r(126, 250 - i * 38, 176, 36, c, 4) + _t(214, 275 - i * 38, t, 17.5))
    o += _torso(62, 204, 68, 102, '#e8960c') + _head(62, 158, .76, 'noa', 'open', 'one', 'flat') + _limb('M90 228Q116 226 118 204', '#e8960c', 13) + _hand(119, 200, SK['noa'], 8)
    o += _torso(370, 206, 70, 100, '#5d7fa8') + _head(370, 160, .76, 'ron', 'side', 'worry', 'wavy', True) + _limb('M342 230Q316 226 330 152', '#5d7fa8', 13) + _limb('M398 230Q418 250 402 262', '#5d7fa8', 13) + _hand(332, 148, SK['ron'], 8) + _drops((410, 116))
    return o + _bub(6, 14, 178, 'ומי מהם רץ עכשיו?', (66, 106), 20, 'b', 66)
T6['final7'] = (430, 320, _mini(_final()))


# a procedure: two words outside, the whole recipe on the wall
def _recipe():
    o = _floor(430, 306)
    o += _g(-2, 216, 120, _r(150, 40, 132, 158, '#fffdf2', 4) + _t(216, 68, 'דג יום', 22) + _s('M166 78L266 78', _I, 2.4) + _t(238, 104, '1. לבדוק', 16.5) + _t(236, 130, '2. לתמחר', 16.5) + _t(238, 156, '3. לרשום', 16.5) + _s('M170 182Q190 174 210 183T262 180', '#c4321f', 2.6)) + _e(216, 42, 5, 5, _R, _I, 2)
    o += _torso(62, 208, 66, 98, _W) + _head(62, 162, .74, 'cook', 'side', 'one', '') + _limb('M88 232Q120 222 142 186', '#e8edf7', 13) + _hand(146, 181, SK['cook'], 8)
    o += _torso(362, 204, 74, 102, '#2f8f86', True) + _head(362, 156, .8, 'dana', 'closed', 'up', 'grin', True) + _tag(366, 250, 1.1) + _limb('M334 228Q306 214 318 184', '#2f8f86', 14) + _hand(320, 180, SK['dana'], 8)
    return o + _bub(312, 14, 112, 'דג יום!', (350, 104), 24, 'b', 352) + _bub(4, 16, 138, ['החלפתי מתכון.', 'שמעת הבדל?'], (64, 110), 18, 'b', 62)
T6['recipe7'] = (430, 320, _mini(_recipe()))


# the fish that sold out becomes famous
def _star():
    o = _floor(430, 306)
    o += _p('M150 306L280 306L312 260L118 260Z', '#d8432f') + _fish(215, 180, .92, 'cool') + _arm('M178 206Q150 196 154 160', 154, 154, w=9) + _arm('M254 206Q280 222 268 246', 267, 250, w=9)
    for x, w, c, sk, hr, m in ((44, 'girl', '#f3a88f', '#e5b088', '#b5532c', False), (388, 'boy', '#9db8e8', '#f0c6a2', '#6b4a2f', True)):
        d = 1 if not m else -1
        o += _torso(x, 226, 62, 80, c) + _head(x, 186, .68, w, 'wide', 'up', 'grin', m, skin=sk, hair=hr) + _limb(f'M{x + d * 26} 246Q{x + d * 58} 240 {x + d * 58} 204', c, 12) + _phone(x + d * 60, 178, 0, _I, .95) + _hand(x + d * 58, 200, sk, 8)
    o += _server(318, 112, .52, 'open', 'o', c='#f3d9d3') + _drops((292, 104), (346, 108))
    for x, y in ((112, 128), (96, 60), (362, 60)): o += _p(f'M{x} {y - 20}L{x + 6} {y - 6}L{x + 20} {y}L{x + 6} {y + 6}L{x} {y + 20}L{x - 6} {y + 6}L{x - 20} {y}L{x - 6} {y - 6}Z', '#ffe27a', _O, 2.4)
    return o + _bub(126, 12, 178, 'בלי פלאש, תודה.', (216, 92), 21, 'b', 216)
T6['star'] = (430, 320, _mini(_star()))


# a server that is on fire says that it is fine
def _fire():
    o = _floor(420, 306)
    o += _flame(68, 128, 1.05) + _flame(150, 126, 1.2) + _flame(110, 118, .9) + _server(108, 118, 1.45, 'happy', 'grin', '', '#f6d7cf') + _flame(46, 304, .9) + _flame(172, 304, 1.0)
    o += _torso(322, 210, 76, 96, '#2f6fd6') + _head(322, 164, .8, 'cook', 'closed', 'up', '', True).replace(_W, _W) + _limb('M292 234Q268 258 296 262', '#2f6fd6', 14) + _limb('M352 234Q376 258 340 264', '#2f6fd6', 14) + _r(284, 236, 62, 52, '#fffdf2', 4, _I, 2.8) + _s('M292 260L304 272L324 248', _G, 5) + _hand(296, 280, SK['cook'], 8) + _hand(338, 282, SK['cook'], 8)
    return o + _bub(20, 6, 176, 'הכול מצוין אצלי!', (112, 116), 21, 'b', 120) + _bub(226, 22, 186, 'הוא אמר שהוא בסדר.', (326, 88), 19, 'b', 326)
T6['fire'] = (420, 320, _mini(_fire()))


# the basket stayed with the other server
def _basket():
    o = _floor(430, 306)
    o += _server(366, 150, 1.2, 'open', 'smile', 'שרת 1') + _server(230, 150, 1.2, 'side', 'flat', 'שרת 2')
    o += _fish(366, 92, .42, 'calm', False) + _p('M330 112L402 112L394 146L338 146Z', '#e9c9a0') + _s('M340 112Q366 70 392 112M348 114L352 144M366 114L366 144M384 114L380 144M334 128L398 128', '#8a5a2b', 2.6)
    o += _torso(76, 214, 72, 92, '#f3a88f') + _head(76, 168, .8, 'girl', 'wide', 'worry', 'shout', skin='#e5b088', hair='#b5532c') + _limb('M106 236Q142 232 148 202', '#f3a88f', 13) + _phone(152, 180, 8) + _hand(148, 200, '#e5b088', 8)
    return o + _bub(12, 12, 160, 'איפה הדג שלי?', (82, 110), 21, 'b', 82) + _bub(180, 82 - 26, 100, 'איזה דג?', (226, 146), 20, 'b', 226)
T6['basket'] = (430, 320, _mini(_basket()))


# who guards the guard
def _guard():
    o = _floor(430, 306)
    o += _r(168, 60, 96, 246, '#8a5a2b', 4) + _s('M182 78L250 78L250 170L182 170ZM182 186L250 186L250 290L182 290Z', '#5a3722', 3) + _r(150, 20, 132, 34, _I, 6) + _t(216, 44, 'כניסה', 22, _W)
    o += _belly(108, 278, 66, 28, '#2f8f86') + _g(-78, 48, 262, _head(48, 262, .62, 'olaf', 'closed', None, 'smile')) + _s('M168 296L190 296M164 284L192 278', '#3b4f7d', 15) + _t(24, 196, 'z', 24, '#5d6a86') + _t(44, 170, 'z', 32, '#5d6a86')
    o += _legs(264, 304, 326, 364) + _belly(346, 226, 52, 48, '#2f8f86') + _head(346, 142, .76, 'olaf', 'wide', 'up', 'grin', True) + _limb('M304 210Q280 236 300 244', '#2f8f86', 15) + _hand(302, 246, SK['olaf'], 9) + _limb('M388 210Q414 190 404 160', '#2f8f86', 15) + _hand(403, 154, SK['olaf'], 9)
    return o + _bub(292, 8, 134, 'אני מחליף.', (350, 84), 21, 'b', 350)
T6['guard'] = (430, 320, _mini(_guard()))


# twelve servers for one soup
def _twelve():
    o = _floor(440, 306)
    for i in range(6):
        x = 34 + i * 74; o += _server(x, 60 + (i % 2) * 12, .84, ('open', 'happy', 'side')[i % 3], ('smile', 'grin', 'o')[i % 3])
    o += _p('M116 244L324 244L336 270L104 270Z', '#fbe9d8') + _s('M132 272L132 306M308 272L308 306', _I, 4.4) + _torso(220, 200, 64, 46, '#9db8e8') + _head(220, 164, .7, 'gran', 'wide', 'worry', 'flat', skin='#f3cba4') + _limb('M196 218Q176 236 194 244', '#9db8e8', 12) + _limb('M246 218Q264 238 248 244', '#9db8e8', 12) + _hand(196, 243, '#f3cba4', 7.5) + _hand(246, 243, '#f3cba4', 7.5) + _e(220, 240, 26, 7, '#e8960c')
    return o + _bub(130, 6, 180, 'רק מרק, תודה.', (222, 128), 22, 'b', 246)
T6['twelve'] = (440, 320, _mini(_twelve()))


# the two breaks
def _b71():
    o = _floor(500, 306)
    o += _fish(198, 128, .86, 'happy', False) + _p('M96 170L300 170Q304 276 262 296L134 296Q92 276 96 170Z', _W) + _p('M298 192Q352 186 344 232Q336 262 288 258L292 242Q322 244 326 224Q328 208 298 210Z', _W) + _p('M90 166L306 166L304 182L92 182Z', '#e6ebf5') + _arm('M160 150Q128 148 120 168', 120, 170, w=9) + _arm('M236 150Q268 148 276 168', 276, 170, w=9) + _s('M112 146Q102 126 112 110Q122 94 112 76M288 142Q278 124 288 108Q298 92 288 74', '#8d98b3', 4)
    o += _torso(424, 214, 74, 92, _W, True) + _head(424, 168, .8, 'cook', 'side', 'one', '', True) + _limb('M394 238Q380 262 402 266', _W, 14) + _hand(406, 266, SK['cook'], 8)
    return o + _bub(330, 14, 166, 'זה היה הקפה שלי.', (420, 88), 19, 'b', 424)
T6['b71'] = (500, 320, _mini(_b71()))


def _b72():
    o = _floor(500, 306)
    o += _server(94, 126, 1.42, 'closed', 'o') + _p('M44 118Q92 92 146 118L142 132Q92 110 48 132Z', '#3b4f7d') + _p('M146 118L172 108L168 124Z', '#3b4f7d') + _t(166, 92, 'z', 26, '#5d6a86') + _t(188, 66, 'z', 34, '#5d6a86')
    o += _torso(262, 214, 72, 92, '#5d7fa8') + _head(262, 170, .78, 'ron', 'happy', 'up', 'smirk', True) + _limb('M232 236Q210 252 176 250', '#5d7fa8', 13) + _hand(172, 250, SK['ron'], 8) + _limb('M290 236Q312 248 316 222', '#5d7fa8', 13) + _r(304, 196, 26, 28, _W, 4, _I, 2.6) + _hand(312, 222, SK['ron'], 8)
    o += _legs(264, 304, 402, 438) + _belly(420, 226, 50, 46, '#2f8f86') + _head(420, 146, .74, 'olaf', 'wide', 'worry', 'shout', True) + _limb('M382 212Q356 216 348 192', '#2f8f86', 15) + _hand(346, 186, SK['olaf'], 9)
    return o + _bub(330, 12, 164, 'גם לו יש הפסקה?', (416, 92), 20, 'b', 420)
T6['b72'] = (500, 320, _mini(_b72()))


# the last slide: 312 messages, and one that cannot wait
def _fin7():
    o = _floor(650, 413)
    import random; r = random.Random(4)
    for i in range(26):
        x, y = 40 + (i % 9) * 38 + r.uniform(-8, 8), 384 - (i // 9) * 34 + r.uniform(-6, 6); o += _g(round(r.uniform(-24, 24)), round(x), round(y), _r(round(x - 27), round(y - 18), 54, 36, ('#ffffff', '#eef3ff', '#fff6e0')[i % 3], 3, _I, 2.4) + _s(f'M{x - 25:.0f} {y - 16:.0f}L{x:.0f} {y + 4:.0f}L{x + 25:.0f} {y - 16:.0f}', _I, 2.2))
    for i, (x, y, a) in enumerate(((90, 60, -20), (170, 110, 14), (60, 160, 10), (250, 50, 22), (300, 130, -12))): o += _g(a, x, y, _r(x - 27, y - 18, 54, 36, _W, 3, _I, 2.4) + _s(f'M{x - 25} {y - 16}L{x} {y + 4}L{x + 25} {y - 16}', _I, 2.2)) + _s(f'M{x - 6} {y - 36}L{x - 2} {y - 26}M{x + 10} {y - 38}L{x + 12} {y - 28}', '#9aa5bd', 2.4)
    o += _torso(520, 250, 96, 164, '#e8960c') + _head(520, 196, 1.0, 'noa', 'wide', 'worry', 'o', True) + _limb('M482 284Q440 300 420 276', '#e8960c', 16) + _hand(416, 272, SK['noa'], 10) + _limb('M560 284Q604 330 572 362', '#e8960c', 16) + _r(530, 316, 48, 64, _I, 6) + _f('M536 324L572 324L572 366L536 366Z', '#dfeafd') + _t(554, 346, '312', 17) + _hand(562, 366, SK['noa'], 9)
    o += _fish(206, 262, .98, 'scared', True) + _arm('M170 292Q148 262 170 214', 171, 208) + _arm('M246 292Q272 262 246 214', 245, 208)
    o += _g(-4, 208, 160, _r(150, 124, 116, 76, '#ffe3dd', 5, _R, 4) + _s('M153 127L208 168L263 127', _R, 3.6)) + _s('M138 116L124 106M208 110L208 92M278 116L292 106', _R, 4)
    return o + _bub(300, 14, 222, 'זאת לא יכולה לחכות!', (258, 132), 23, 'b', 330)
T6['fin7'] = (650, 428, _mini(_fin7()))
NEW7 = ['recipe7', 'cover7', 'o71', 'o72', 'o73', 'o74', 'o75', 'o76', 'light', 'temp', 'loop7', 'p69', 'snail', 'hatch', 'final7', 'star', 'fire', 'basket', 'guard', 'twelve', 'b71', 'b72', 'fin7']
for _k in NEW7: assert not any(c in T6[_k][2] for c in '\u2014\u2013\u05be\u2026'), _k
