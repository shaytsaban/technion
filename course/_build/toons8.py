# Meeting 8: original pencil cartoons, in the hand of toons6.py and toons7.py (exec'd into the same names after them).
# New in the cast: the database itself, a can with a face, that lives under the bar and goes to sleep when Olaf turns off the power.
def _dbc(x, y, k=1.0, eyes='open', mouth='flat', c='#cfe3f7', d='#a9c8ea'):
    """The database. x = its middle, y = its top; 104 k wide, 112 k high."""
    L = _L(x, y, k)
    o = L.p('M-52 14L-52 98Q-52 114 0 114Q52 114 52 98L52 14Q52 30 0 30Q-52 30 -52 14Z', c) + L.p('M-52 14Q-52 -2 0 -2Q52 -2 52 14Q52 30 0 30Q-52 30 -52 14Z', d) + L.l('M-52 84Q-52 98 0 98Q52 98 52 84', 2.6, '#6f8fb8')
    if eyes == 'closed': o += L.l('M-30 52Q-19 63 -8 52M8 52Q19 63 30 52', 3.4)
    else: o += ''.join(L.e(a, 52, 12, 13, _W, 2.6) + L.fe(a + (0 if eyes == 'open' else 4), 53, 5, 5.4, _I) for a in (-19, 19))
    if eyes == 'wide': o += L.l('M-34 36Q-22 28 -9 34M9 34Q22 28 34 36', 3.2)
    return o + {'flat': L.l('M-10 76L10 75', 3), 'o': L.e(0, 77, 8, 9, '#7a1f1f', 2.6), 'smile': L.l('M-12 73Q0 84 12 73', 3)}[mouth]


# ---------------------------------------------------------------- the title: ten past eleven at night
def _cover8():
    o = _floor(660, 437)
    # the bistro at night: a window with a moon, a sign, the bar
    o += _r(356, 26, 116, 88, '#2b3763', 5) + _f('M424 44Q398 52 404 74Q414 94 438 84Q416 78 414 62Q414 50 424 44Z', '#ffe08a') + _f('M376 50L379 57L386 58L380 62L382 69L376 65L370 69L372 62L366 58L373 57Z', '#ffe08a')
    o += _s('M556 40L520 74M556 40L592 74', _I, 2.6) + _r(500, 74, 112, 46, '#fff3cf', 6) + _t(556, 105, 'סגור', 28, _R)
    o += _p('M326 206L648 206L656 230L318 230Z', '#e9c9a0') + _p('M330 230L648 230L648 436L330 436Z', '#6d7ba6') + _p('M330 230L352 230L352 436L330 436ZM626 230L648 230L648 436L626 436Z', '#c98d4a')
    # the database, asleep under it
    o += _dbc(500, 292, 1.18, 'closed', 'smile') + _p('M446 304Q500 262 556 304L550 322Q500 290 452 322Z', '#c4421f') + _p('M556 304L598 292L590 314Z', '#c4421f') + _e(600, 304, 8, 8, _W, _I, 2.4)
    o += _p('M424 384Q500 362 580 386L590 432L414 432Z', '#ffd37a') + _s('M452 380L446 430M500 374L500 430M548 380L556 430', '#c98d12', 2.4)
    o += _t(604, 284, 'z', 26, _W) + _t(388, 300, 'z', 28, _W) + _t(372, 268, 'z', 36, _W)
    # four servers, wide awake
    o += _server(206, 226, .92, 'side', 'flat') + _server(286, 226, .92, 'open', 'o') + _server(190, 320, .94, 'open', 'flat') + _server(274, 320, .94, 'open', 'smile')
    o += _limb('M310 372Q332 372 344 352', '#dfe6f5', 10) + _e(346, 346, 9, 9, '#dfe6f5', _I, 2.4) + _s('M360 332L370 322M364 346L378 344', _R, 3.2)
    # a diner at home
    o += _legs(382, 436, 54, 90) + _torso(72, 236, 92, 152, '#f3a88f') + _head(70, 184, .88, 'girl', 'wide', 'worry', 'o', False, skin='#e5b088', hair='#7a4526')
    o += _limb('M104 262Q140 290 118 312', '#f3a88f', 15) + _phone(112, 300, 8, _I, 1.15) + _hand(120, 318, '#e5b088', 9)
    o += _bub(8, 52, 190, 'שולחן לשבעה?', (84, 128), 25, 'b', 84)
    return o + _bub(150, 134, 170, ['שאלנו אותו.', 'הוא נוחר.'], (268, 224), 23, 'b', 262)
T6['cover8'] = (660, 450, _mini(_cover8()))


# ---------------------------------------------------------------- the last slide of meeting 7: Olaf saves electricity
def _fin8():
    o = _floor(650, 413)
    # the servers of the site, on their shelf
    o += _r(24, 74, 196, 34, _W, 6) + _t(122, 99, 'השרתים של האתר', 21)
    o += ''.join(_server(x, 128, .66, 'side', 'o') for x in (44, 96, 148, 200)) + _p('M12 210L232 210L232 224L12 224Z', '#c98d4a')
    # the database
    o += _dbc(270, 288, 1.12, 'wide', 'o') + _limb('M326 334Q358 322 366 292', '#cfe3f7', 11) + _e(367, 286, 9, 9, '#cfe3f7', _I, 2.4) + _limb('M214 334Q188 322 184 292', '#cfe3f7', 11) + _e(184, 286, 9, 9, '#cfe3f7', _I, 2.4)
    o += _s('M328 392Q396 408 412 360L412 206', _I, 4)
    # the switch
    o += _r(376, 118, 72, 92, '#eef2fa', 7) + _t(412, 142, 'חשמל', 20) + _r(400, 152, 24, 46, '#c9d3e8', 5, _I, 2.4) + _p('M402 176L422 176L426 200L398 200Z', _R)
    # Olaf on his way out
    o += _legs(346, 412, 512, 560) + _belly(536, 282, 68, 66, '#2f8f86') + _p('M494 224Q536 250 580 224L580 246Q536 272 494 246Z', '#d8432f') + _p('M502 244L522 254L514 304L494 298Z', '#d8432f') + _head(534, 176, .98, 'olaf', 'happy', 'up', 'grin', True)
    o += _limb('M480 262Q446 250 428 204', '#2f8f86', 18) + _hand(425, 196, SK['olaf'], 11) + _limb('M596 270Q624 292 612 330', '#2f8f86', 18) + _hand(610, 336, SK['olaf'], 10) + _r(588, 340, 44, 36, '#8a5a2b', 5) + _s('M600 340Q610 326 620 340', _I, 3)
    o += _bub(430, 14, 212, ['לילה טוב!', 'חוסכים בחשמל.'], (530, 116), 23, 'b', 540)
    return o + _bub(222, 236, 150, 'רגע! והאתר?', (276, 284), 22, 'b', 280)
T6['fin8'] = (650, 428, _mini(_fin8()))
for _k in ('cover8', 'fin8'): assert not any(c in T6[_k][2] for c in '\u2014\u2013\u05be\u2026'), _k
