# Meeting 8, first draft: the hook on the title slide, the closing slide, and a few pencil marks where one number or one word carries the slide.
PEN('a-worth', 3, ('ring', '"8,100"', 'r'))
PEN('a-home', 2, ('und', '"אולאף כיבה את החשמל"', 'r'))
PEN('d-fish', 3, ('hl', '"ששתי שורות יתפסו את אותו שולחן"'))
PEN('b-control', 3, ('und', '"תופסים גם שורה שחסרה"', 'b'))
PEN('c-rules', 3, ('hl', '"חל על כל כתיבה"'))
PEN('f-week', 1, ('ring', '"ירד ב-14"', 'g'))

for _s in SL:
    if _s.get('body'):
        for _c, _k in (('✔', 'ok6'), ('✘', 'no6')): _s['body'] = _s['body'].replace(f'<b class="ct">{_c}', f'<b class="ct {_k}">{_c}')

if MODE != 'pdf':
    _a, _b = LMETA['h1']
    LMETA['h1'] = (_a, _b + '</span></h1><div class="cv"><p><b>' + TX('שבת, 23:10.') + '</b></p><p>' + TX('נעמה רוצה שולחן לשבעה.') + '</p><p>' + TX('ארבעה שרתים עונים לה מיד:') + '</p><p>' + TX('״משהו השתבש״.') + '</p></div><div class="cvs">' +
                   TX('המסד יושב במחשב שמתחת לבר, **והביסטרו סגור.** כמה שולחנות הולכים כך לאיבוד?') + '</div><p style="margin-top:22px"><span class="chip">טיוטה ראשונית</span></p></div><div class="opart cvart">' + TN('cover8', 648) + '</div><div hidden><h1><span>')
    _nx = ''.join(f'<div class="nxa {c}"><b>{TX(h)}</b> <small dir="ltr">{e}</small><p>{TX(t)}</p></div>' for c, h, e, t in (
        ('a', 'מודל שפה', 'LLM', 'קורא 312 הודעות של סועדים, ומסמן מה דחוף.'),
        ('b', 'טעות שעולה ביוקר', 'False negative', 'הודעה דחופה שהמודל סימן ״רגילה״.'),
        ('c', 'אדם באמצע', 'Human in the loop', 'מתי סומכים על המודל, ומתי שואלים.')))
    LMETA['next_h'] = LMETA['next_h'] + '</span></h1><div class="nxt7">' + _nx + '</div><div class="opart cvart">' + TN('fin7', 640) + '</div><h1 hidden><span>'
    LMETA['next_t'] = ''
