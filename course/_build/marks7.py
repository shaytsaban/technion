# Meeting 7: the drawings that open each part, and the first and last slides.
for _i, _k in enumerate(('o71', 'o72', 'o73', 'o74', 'o75', 'o76'), 1): OP(f'p-{_i}', _k, 438)

for _s in SL:
    if _s.get('body'):
        for _c, _k in (('✔', 'ok6'), ('✘', 'no6')): _s['body'] = _s['body'].replace(f'<b class="ct">{_c}', f'<b class="ct {_k}">{_c}')

if MODE != 'pdf':
    _a, _b = LMETA['h1']
    LMETA['h1'] = (_a, _b + '</span></h1><div class="cv"><p><b>' + TX('יום חמישי, 20:47.') + '</b></p><p>' + TX('לידיה משולחן 4, סועדת באתר,') + '</p><p>' + TX('ושליח. באותה שנייה.') + '</p><p>' + TX('כולם קיבלו ״ההזמנה התקבלה״.') + '</p></div><div class="cvs">' +
                   TX('שלוש הזמנות, **דג אחד.** מי מתקשר להתנצל?') + '</div></div><div class="opart cvart">' + TN('cover7', 648) + '</div><div hidden><h1><span>')
    _nx = ''.join(f'<div class="nxa {c}"><b>{TX(h)}</b> <small dir="ltr">{e}</small><p>{TX(t)}</p></div>' for c, h, e, t in (
        ('a', 'מודל שפה', 'LLM', 'קורא 312 הודעות של סועדים, ומסמן מה דחוף.'),
        ('b', 'טעות שעולה ביוקר', 'False negative', 'הודעה דחופה שהמודל סימן ״רגילה״.'),
        ('c', 'אדם באמצע', 'Human in the loop', 'מתי סומכים על המודל, ומתי שואלים.')))
    LMETA['next_h'] = LMETA['next_h'] + '</span></h1><div class="nxt7">' + _nx + '</div><div class="opart cvart">' + TN('fin7', 640) + '</div><h1 hidden><span>'
    LMETA['next_t'] = ''
