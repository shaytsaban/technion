# Course hub. Run: python3 build_hub.py  ->  ../index.html
# A meeting without a recording yet gets the placeholder box; put a YouTube id in REC to embed it.
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
exec(open(os.path.join(H, 'plan.py'), encoding='utf8').read())
n = lambda s: f'<span class="n">{s}</span>'
DK = {i: open(os.path.join(H, '..', 'lectures', f'lecture-{i}', 'presentation.html'), encoding='utf8').read().count('<section class="slide') for i in (1, 2, 3, 4, 5, 6, 7, 8, 9)}
AK = {i: len(__import__('json').load(open(os.path.join(H, 'tests', f'manifest-{i}.json'), encoding='utf8'))) for i in (1, 2, 3, 4, 5, 6, 7, 8, 9)}
for i in (6, 7, 8):   # the same number the opening slide shows, live environments included
    AK[i] = int(re.search(r'(\d+)(?:</\w+>)*\s*פעילויות בתוך השקפים', open(os.path.join(H, '..', 'lectures', f'lecture-{i}', 'presentation.html'), encoding='utf8').read())[1])
NS, NA = DK[1], AK[1]
BUILT = {1, 2, 3, 4, 5, 6, 7, 8, 9}
DRAFT = {7, 8, 9}   # built, not yet taught: marked as a draft
REC = {1: 'ArdtFDfc7O8', 2: 'GZYMzYwv_EY', 3: '-vAvILnFfag', 4: ['jAmf_io2EpU', 'HYdKV9iqxbc'], 5: ['_EwWDeCV7qs', 'viTpEz17ZhQ'], 6: 'oDL0IheVKrw'}     # meeting -> YouTube id, or a list of ids when the recording is in parts
css = open(os.path.join(H, 'shell', 'hub.css'), encoding='utf8').read() + '''
.hero h1{font-size:clamp(38px,7vw,64px)}.hero .h1s{font-size:clamp(20px,3vw,28px);font-weight:700;color:#7fe3d6;margin-top:6px;line-height:1.25}
.cred{margin-top:18px;display:inline-block;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.28);border-radius:14px;padding:10px 18px;font-size:16px;line-height:1.55;color:#e4ebfb}.cred b{color:#ffd37a}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:-34px;position:relative;z-index:2}
.fact{background:#fff;border-radius:18px;padding:16px 20px;box-shadow:0 2px 0 var(--line),0 14px 34px rgba(22,33,58,.1);border-top:6px solid var(--coral)}
.fact:nth-child(2){border-top-color:#0f9d90}.fact:nth-child(3){border-top-color:#e8960c}.fact:nth-child(4){border-top-color:#27447f}
.fact .fi{font-size:28px;line-height:1}.fact b{display:block;font-size:19px;font-weight:800;color:var(--navy2);margin-top:6px}.fact>span{display:block;font-size:15.5px;color:var(--ink2);line-height:1.4;margin-top:2px}
.fact a{direction:ltr;unicode-bidi:isolate;display:inline-block;text-decoration:underline;overflow-wrap:anywhere}
.halves{display:flex;gap:10px;margin-top:16px;font-weight:800;font-size:15.5px;flex-wrap:wrap}
.halves>span{border-radius:99px;padding:5px 16px}.halves .a{background:#dff5f2;color:#087469}.halves .b{background:#ece8ff;color:#4f33c9}.halves .c{background:#fff0d2;color:#a86703}.halves .d{background:#ffe3dc;color:#b8391f}
.funnel{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;align-items:center}.funnel span{background:#fff;border-radius:14px;padding:8px 14px;font-weight:800;color:var(--navy2);box-shadow:0 2px 0 var(--line);font-size:16px}.funnel i{font-style:normal;color:var(--coral);font-weight:800}.funnel span.now{background:var(--coral);color:#fff}
.rec1{margin-top:18px}.recbig{position:relative;aspect-ratio:16/9;border-radius:16px;background:linear-gradient(150deg,#0f1b33,#27447f);display:grid;place-items:center;color:#d6e0f7}.rb-in{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:16px}.rb-in b{color:#fff;font-size:20px}.rb-play{width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center;font-size:24px;color:#fff;direction:ltr}
.pc{min-height:150px}.pc small{display:block;font-size:13.5px;color:var(--ink2);margin-top:4px;line-height:1.35}
.plan{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:14px}
.pc{position:relative;background:#fff;border-radius:16px;padding:14px 16px 36px;box-shadow:0 2px 0 var(--line);border-right:7px solid #0f9d90;display:block;color:inherit;text-decoration:none;min-height:124px;transition:transform .15s}
.pc:hover{transform:translateY(-3px)}.pc.b{border-right-color:#6d4df2}.pc.c{border-right-color:#e8960c}.pc.d{border-right-color:#c4421f}
.pc.on{box-shadow:0 0 0 3px var(--coral),0 14px 30px rgba(255,106,77,.22)}
.pc .pn{display:inline-grid;place-items:center;min-width:32px;height:32px;border-radius:10px;background:var(--navy2);color:#fff;font-weight:800;font-size:17px;margin-bottom:6px}
.draft{display:inline-block;background:#fff0d2;color:#a86703;border:1px solid #e8960c;border-radius:99px;padding:1px 12px;font-size:15px;font-weight:800;vertical-align:middle;margin-right:8px}
.pc b{display:block;font-size:17px;line-height:1.3;font-weight:800;color:var(--navy2)}
.pc em{position:absolute;bottom:10px;right:16px;font-style:normal;font-size:13px;font-weight:800;color:var(--mut);background:#eef0f6;border-radius:99px;padding:1px 12px}
.pc.on em{background:var(--coral);color:#fff}
.cgrid{grid-template-columns:1fr 1fr 1fr}
.lec.up .lec-head{padding-bottom:6px}.lec.up .lec-n{background:#8a93aa;width:52px;height:52px;font-size:24px;border-radius:14px}.lec.up .lec-head h3{font-size:21px}
.upb{display:grid;grid-template-columns:1.5fr 1fr;gap:24px;padding:4px 30px 22px;align-items:center}
.upb p{font-size:16px;color:var(--ink2);line-height:1.5}.upb .soon{margin-top:6px;font-weight:700;color:var(--mut)}
.recsm{position:relative;aspect-ratio:16/6;border-radius:14px;background:linear-gradient(150deg,#0f1b33,#27447f);display:flex;gap:12px;align-items:center;justify-content:center;color:#d6e0f7;font-size:15px}
.recsm .play{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center;font-size:16px;color:#fff;direction:ltr}.recsm b{color:#fff;display:block;font-size:15.5px}
@media (max-width:900px){.plan{grid-template-columns:repeat(2,1fr)}.facts{grid-template-columns:repeat(2,1fr)}.cgrid{grid-template-columns:1fr}.upb{grid-template-columns:1fr;padding:4px 18px 18px}}
@media (max-width:560px){.plan{grid-template-columns:1fr}.pc{min-height:0}.facts{grid-template-columns:1fr;margin-top:-22px}}
'''
lk = lambda k, href, e, b, d: f'<a class="lk {k}" href="{href}" target="_blank" rel="noopener"><span class="e">{e}</span><span><b>{b}</b><span class="d">{d}</span></span></a>'
plan = ''.join(f'<a class="pc {k}{" on" if i in BUILT else ""}" href="#lesson-{i}"><span class="pn">{n(i)}</span><b>{t}</b><small>התוצר: {p}</small><em>{("טיוטה ראשונית" if i == 8 else "טיוטה") if i in DRAFT else ("באתר" if i in BUILT else "בקרוב")}</em></a>' for i, t, d, k, p in PLAN)
FUN = ['תהליך עסקי', 'החלטה', 'דרישות', 'נתונים', 'שאילתות', 'מערכת', 'לוח מחוונים', 'בקרה ותקשורת']
funnel = '<i>←</i>'.join(f'<span class="{"now" if j < 5 else ""}">{x}</span>' for j, x in enumerate(FUN))


def rec(i, big=False):
    if i in REC:
        ids = REC[i] if isinstance(REC[i], list) else [REC[i]]
        lab = lambda j: f'<p style="font-size:15px;font-weight:700;margin:{"12px" if j else "0"} 0 6px">חלק {n(j + 1)} מתוך {n(len(ids))}</p>' if len(ids) > 1 else ''
        part = lambda j: f', חלק {j + 1} מתוך {len(ids)}' if len(ids) > 1 else ''
        return ''.join(f'{lab(j)}<div class="recbox"><iframe src="https://www.youtube-nocookie.com/embed/{v}" title="הקלטת מפגש {i}{part(j)}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>' for j, v in enumerate(ids))
    if big:
        return f'<div class="recbig"><div class="rb-in"><span class="rb-play">&#9654;</span><b>הקלטת מפגש {n(i)}</b><span>תועלה לאחר המפגש</span></div></div>'
    return f'<div class="recsm" id="rec-{i}"><span class="play">&#9654;</span><span><b>הקלטת מפגש {n(i)}</b>תועלה לאחר המפגש</span></div>'


ups = ''.join(f"""<article class="lec up" id="lesson-{i}"><div class="lec-head"><div class="lec-n">{i}</div><div><h3>{t}</h3><div class="sub">מפגש {n(i)} · בקרוב</div></div></div>
<div class="upb"><div><p>{d}</p><p class="soon">התוצר של המפגש: {p}. המצגת והסיכום יעלו לאתר לקראת המפגש.</p></div>{rec(i)}</div></article>""" for i, t, d, k, p in PLAN if i not in BUILT)
html = f"""<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ניתוח מערכות וניהול פרויקטים בעידן ה-AI | נתונים, מערכות ובינה מלאכותית</title>
<meta name="description" content="אתר המפגשים של ד״ר שי צבאן בתוכנית ניתוח מערכות וניהול פרויקטים בעידן ה-AI, הטכניון, היחידה ללימודי חוץ: מצגות אינטראקטיביות, סיכומים והקלטות.">
<link rel="stylesheet" href="assets/fonts.css">
<style>{css}</style>
</head>
<body>
<header class="hero"><div class="wrap">
<div class="kick"><span>הטכניון, היחידה ללימודי חוץ</span></div>
<h1>ניתוח מערכות וניהול פרויקטים בעידן ה-AI</h1>
<div class="h1s">נתונים, מערכות ובינה מלאכותית: מהתהליך העסקי ועד לוח הבקרה</div>
<p class="lead">בחלק הזה של התוכנית עוברים את הדרך כולה על מקרה אחד, ביסטרו אולאף: מבינים את התהליך ואת ההחלטה, מגדירים דרישות, בונים מודל נתונים, קוראים שאילתות, מחברים מערכת, ומציגים למנהל. עוזר ה-AI כותב מהר. מה לכתוב, ולמה, ואיך בודקים שזה נכון, מחליטים אתם. לכל מפגש: מצגת אינטראקטיבית עם פעילויות ובדיקה מיידית, סיכום כתוב, והקלטה.</p>
<p class="meta">ד״ר שי צבאן · {n(len(PLAN))} מפגשים מתוכננים · בכל מפגש תוצר אחד לתיק המערכת</p>
<div class="cred">בחלק שלנו לומדים את התשתית ואת ההבנה. <b>ד״ר עופרה אור</b> תיקח את הידע הזה לרמת פריסת הפרויקט בשטח, בפועל. היבטים מעשיים יינתנו במידה מסוימת גם בחלק שלנו.</div>
</div></header>
<main class="wrap">
<section class="facts">
<div class="fact"><div class="fi">🧭</div><b>משפך אחד</b><span>שמונה תחנות, מהתהליך העסקי ועד הבקרה. כל מפגש מתקדם תחנה.</span></div>
<div class="fact"><div class="fi">🍽️</div><b>מקרה אחד</b><span>ביסטרו אולאף מלווה את כל המפגשים. מתחילים מאפס: עסק בלי מערכת, ומערכת בסיסית אחת.</span></div>
<div class="fact"><div class="fi">🔎</div><b>קוראים, לא מקלידים</b><span>שאילתות נבנות קליק אחר קליק, עם הסבר לכל חלק. הכתיבה נעשית בעזרת כלי AI.</span></div>
<div class="fact"><div class="fi">✉️</div><b>פניות למרצה</b><span><a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a><br>יש לציין את שם המוסד ואת שם הקורס.</span></div>
</section>
<section class="block" id="plan">
<h2 class="sec">תוכנית המפגשים</h2>
<div class="funnel">{funnel}</div>
<p class="cnote">שלוש התחנות הראשונות נלמדו במפגש {n(1)}. תחנת הנתונים נלמדה במפגשים {n(2)} עד {n(4)}. תחנת השאילתות התחילה במפגש {n(4)}, ומפגש {n(5)} משלים אותה.</p>
<div class="halves"><span class="a">מפגש {n(1)}: להבין לפני שבונים</span><span class="b">מפגשים {n(2)} עד {n(5)}: נתונים ושאילתות</span><span class="c">מפגשים {n(6)} עד {n(9)}: מערכת ובינה מלאכותית</span><span class="d">מפגשים {n(10)} עד {n(13)}: לראות, לבקר, להציג</span></div>
<div class="plan">{plan}</div>
<p class="cnote">ייתכנו שינויים בסדר הנושאים, במספר המפגשים ובקצב ההתקדמות. החומרים של כל מפגש עולים לאתר לקראת המפגש.</p>
</section>
<section class="block">
<h2 class="sec">המפגשים</h2>
<article class="lec" id="lesson-1">
<div class="lec-head"><div class="lec-n">1</div><div><h3>מהתהליך העסקי לדף המערכת</h3><div class="sub">מפגש {n(1)} · {n(DATES[1])} · {n(5)} שעות</div></div></div>
<div class="lec-body">
<div><h4>מה עושים במפגש</h4><ul class="learn">
<li>האדריכל והקבלן: מה עוזר AI עושה היטב, ומה נשאר באחריותנו</li>
<li>התהליך העסקי: מצב קיים, נקודות כשל עם מספרים, מצב רצוי</li>
<li>מנתון להחלטה, ותכנון מההחלטה אחורה</li>
<li>מבעיה לדרישה שאפשר לבדוק: סיפור משתמש ותנאי קבלה</li>
<li>למה מגדירים ישויות, מתי רצה שאילתה, ושאילתות ושגיאות נפוצות קליק אחר קליק</li>
<li>עבודה עם עוזר AI: הנחיה בארבעה חלקים, שלוש מלכודות, ביקורת פלט</li>
<li>הודעה למנהל: ממצא, משמעות, בקשה</li>
<li>דף המערכת, ותרגילים מסכמים על מקרה חדש</li>
</ul>
<div class="rec1" id="rec-1"><h4>הקלטת המפגש</h4>{rec(1, True)}</div>
</div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-1/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש</b><span class="d">{n(NS)} שקפים ו-{n(NA)} פעילויות: מיון, סידור, פאזלים של הרכבה, שאילתות ושגיאות נפוצות מונפשות, ושאלות קצרות לכיתה. כל רעיון נבנה קליק אחר קליק.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי המפגש, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-1/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, דוגמאות, הפעילויות עם התשובות, התרגילים עם ההסברים, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>3. תרגול</h5><div class="links">
<a class="lk p" href="lectures/lecture-1/presentation.html#q-open"><span class="e">✍️</span><span><b>תרגילים מסכמים, בתוך המצגת</b><span class="d">שמונה שאלות על מקרה חדש, מהקל אל הקשה, עם הסבר לכל תשובה.</span></span></a>
</div></div>
</div>
</div>
<div class="todo"><h4>📝 עד מפגש {n(2)}</h4><ol>
<li><b>לחזור</b> על דף המערכת של ביסטרו אולאף ועל הסיכום הכתוב.</li>
<li><b>לתרגל</b> את שמונת התרגילים המסכמים שבסוף המצגת.</li>
<li><b>רשות, למי שרוצה להעמיק:</b> למלא את תבנית שבע השורות על תהליך אחד מהעבודה שלכם.</li>
</ol></div>
</article>
<article class="lec" id="lesson-2">
<div class="lec-head"><div class="lec-n">2</div><div><h3>מישויות לטבלאות</h3><div class="sub">מפגש {n(2)} · {n(DATES[2])} · {n(5)} שעות</div></div></div>
<div class="lec-body">
<div><h4>מה עשינו במפגש</h4><ul class="learn">
<li>מהתהליך לנתונים: כל שורה בטבלה היא עקבה של אירוע, ומתחילים מהשאלות של המנהל</li>
<li>הגיליון של אתי: תקלות עדכון, הוספה ומחיקה, ונרמול שנבנה צעד אחר צעד</li>
<li>מה מותר לכתוב בכל עמודה: סוגי נתונים ואילוצים, קודם בתמונה ואחר כך ב-SQL</li>
<li>מזהה ראשי ומפתח זר, עם ניסיונות לשבור אותם במסד</li>
<li>קשרים: שלושה סוגים על שורות אמיתיות, ורגל העורב</li>
<li>שורות ההזמנה, התרשים המלא ופקודות ה-SQL עברו למפגש {n(3)}</li>
</ul>
<div class="rec1" id="rec-2"><h4>הקלטת המפגש</h4>{rec(2, True)}</div>
</div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-2/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש</b><span class="d">{n(DK[2])} שקפים ו-{n(AK[2])} פעילויות, עד הקשרים: תרשים זרימה מונפש, גיליון שנשבר מול העיניים, הדמיה של כלי מסד נתונים שבה כל פקודת SQL רצה באמת, מיון, פאזלים ושאלות קצרות לכיתה.</span></span></a>
</div></div>
<div class="grp"><h5>2. אחרי המפגש, לחזרה</h5><div class="links">
<a class="lk s" href="lectures/lecture-2/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, דוגמאות, כל פקודת SQL עם התוצאה שלה, והפעילויות עם התשובות והנימוקים.</span></span></a>
</div></div>
</div>
</div>
<div class="todo"><h4>📝 עד מפגש {n(3)}</h4><ol>
<li><b>לחזור</b> על המצגת ועל הסיכום הכתוב של מפגש {n(2)}, עד המפתח הזר והקשרים.</li>
<li><b>מה שהיה מהיר מדי ב-SQL</b> נפתח מחדש בתחילת מפגש {n(3)}, בחזרה איטית, צעד אחר צעד.</li>
<li><b>רשות:</b> לפתוח את <a href="lab/" target="_blank" rel="noopener">מעבדת ה-SQL</a> ולעבור על מסלול א, ״הכירו את הכלי״.</li>
</ol></div>
</article>
<article class="lec" id="lesson-3">
<div class="lec-head"><div class="lec-n">3</div><div><h3>מהתרשים למסד עובד</h3><div class="sub">מפגש {n(3)} · {n(DATES[3])} · {n(5)} שעות</div></div></div>
<div class="lec-body">
<div><h4>מה עשינו במפגש</h4><ul class="learn">
<li>חזרנו לאט, מדרגה אחר מדרגה: סוגי נתונים, CREATE TABLE מילה אחר מילה, כללים, INSERT, מזהה ראשי, מפתח זר וקשרים</li>
<li>בכל מדרגה: קודם מסבירים ומראים, ואחר כך גוררים בעצמכם שדות, ערכים ומילות SQL, עם רמזים הדרגתיים</li>
<li>מעבדת SQL בדפדפן: מסד אמיתי, משימות עם סיפור עסקי, רמז, ״בנו לי״ ו״דלגו״</li>
<li>איך מכניסים SQL למסד: כפתור טעינה, העתקה והדבקה, ופתיחת קובץ SQL</li>
<li>הזמנה עם כמה מנות: שבעה צעדים, מהקשר של רבים לרבים ועד טבלת הקישור</li>
<li>טבלת הקישור ב-SQL, התרשים המלא והפקודות שמשנות פתחו את מפגש {n(4)}</li>
</ul>
<div class="rec1" id="rec-3"><h4>הקלטת המפגש</h4>{rec(3, True)}</div>
</div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-3/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש</b><span class="d">{n(DK[3])} שקפים ו-{n(AK[3])} פעילויות, עד טבלת הקישור: חזרה איטית עם פעילויות גרירה, סיור במעבדה, וכל פקודת SQL רצה באמת.</span></span></a>
<a class="lk p" href="lab/" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>מעבדת SQL</b><span class="d">מסד נתונים אמיתי בדפדפן, בלי התקנה. מסלולים של משימות עם סיפור עסקי, רמזים, ״בנו לי״ ו״דלגו״. ההתקדמות נשמרת בדפדפן.</span></span></a>
<a class="lk s" href="lectures/lecture-3/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, דוגמאות, כל פקודה עם התוצאה שלה, מדריך למעבדה, הפעילויות עם התשובות, ומילון מושגים.</span></span></a>
</div></div>
</div>
</div>
<div class="todo"><h4>📝 עד מפגש {n(4)}</h4><ol>
<li><b>לחזור</b> על המצגת ועל הסיכום הכתוב של מפגש {n(3)}: שבע המדרגות, המעבדה, וטבלת שורות ההזמנה.</li>
<li><b>במעבדה:</b> מסלולים א ו-ב, בקצב שלכם. אפשר לבקש רמז, ״בנו לי״ או ״דלגו״ בכל משימה.</li>
<li><b>עבודת הבית,</b> תיק מודל הנתונים של העמותה, נמצאת בכרטיס של מפגש {n(4)}, כי רובה נשען על החומר שלו.</li>
</ol></div>
</article>
<article class="lec" id="lesson-4">
<div class="lec-head"><div class="lec-n">4</div><div><h3>מהמודל המלא לשאלות של מנהל</h3><div class="sub">מפגש {n(4)} · {n(DATES[4])} · {n(5)} שעות</div></div></div>
<div class="lec-body">
<div><h4>מה עשינו במפגש</h4><ul class="learn">
<li>פתחנו בהמשך של מפגש {n(3)}: טבלת הקישור ב-SQL, עם שני מפתחות זרים, והחשבונית נבנית מחדש בשאילתה אחת</li>
<li>התרשים המלא של הביסטרו: שש טבלאות, חמישה קשרים, ומסלול לכל דרישה</li>
<li>פקודות שמשנות: UPDATE, DELETE ו-ALTER, הסקריפט המלא, מילון הנתונים ותיק מודל הנתונים</li>
<li>שבוע שלם של הזמנות במסד (נתונים בדויים), והלוח של אולאף: עשר שאלות של מנהל</li>
<li>קוראים שאילתה בסדר שבו המסד קורא אותה, מסננים וממיינים: WHERE, DISTINCT, LIKE, BETWEEN, ערך חסר (NULL), ORDER BY ו-LIMIT</li>
<li>מסכמים: COUNT, SUM, AVG, MIN ו-MAX. אחרי כל נושא, הפעלה קצרה במסד אמיתי שנפתח מעל השקף</li>
<li>קיבוץ, צירוף טבלאות וההחלטה ממשיכים במפגש {n(5)}</li>
</ul>
<div class="rec1" id="rec-4"><h4>הקלטת המפגש</h4>{rec(4, True)}</div>
</div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-4/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש</b><span class="d">{n(DK[4])} שקפים ו-{n(AK[4])} פעילויות: קודם ההמשך של מפגש {n(3)}, ואחר כך השאלות למסד. כל פקודה וכל שאילתה רצות באמת, ופעילויות גרירה עם רמזים.</span></span></a>
<a class="lk p" href="lab/?m=G1" target="_blank" rel="noopener"><span class="e">⚡</span><span><b>הפעלות במסד: מסלול ״הפעלות מפגש 4״</b><span class="d">אחת עשרה הפעלות קצרות, לפי הסדר של המצגת. כל אחת: שאילתה שנפתחת בעורך, ושניים או שלושה צעדים מדויקים.</span></span></a>
<a class="lk p" href="lab/?m=C1" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>מעבדת SQL: מסלולים C, D ו-F</b><span class="d">שורות ההזמנה (C), פקודות שמשנות (D), ו״השאלות של אולאף״ (F1 עד F7). F8 עד F12 שייכות למפגש {n(5)}.</span></span></a>
<a class="lk s" href="lectures/lecture-4/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, כל פקודה וכל שאילתה עם התוצאה שלה, ההפעלות, הפעילויות עם התשובות, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>2. תרגול</h5><div class="links">
<a class="lk p" href="lectures/lecture-4/presentation.html#q-open"><span class="e">✍️</span><span><b>תרגילים מסכמים, בתוך המצגת</b><span class="d">שתים עשרה משימות על מודל הנתונים של עמותת ״יד שנייה״, מהקל אל הקשה, עם הסבר לכל תשובה.</span></span></a>
<a class="lk p" href="lectures/lecture-3/homework.html" target="_blank" rel="noopener"><span class="e">🏠</span><span><b>עבודת בית: תיק מודל הנתונים של העמותה</b><span class="d">דף עבודה מקוון בשבעה חלקים: ממלאים בדפדפן, התשובות נשמרות, ושומרים כ-PDF להגשה. את חלק ו עושים במעבדה, במסלול ״העמותה: עבודת הבית״.</span></span></a>
<a class="lk s" href="lectures/lecture-3/homework.pdf" target="_blank" rel="noopener"><span class="e">🖨️</span><span><b>עבודת הבית להדפסה (PDF)</b><span class="d">אותו דף עבודה, למי שמעדיף לכתוב על נייר.</span></span></a>
</div></div>
</div>
</div>
<div class="todo"><h4>📝 עד מפגש {n(5)}</h4><ol>
<li><b>לחזור</b> על המצגת ועל הסיכום הכתוב של מפגש {n(4)}: טבלת הקישור, התרשים המלא, הפקודות, ואחר כך סדר הקריאה והסיכומים.</li>
<li><b>במעבדה:</b> המסלולים C ו-D, אחת עשרה ההפעלות במסלול ״הפעלות מפגש 4״, והמשימות F1 עד F7.</li>
<li><b>עבודת הבית:</b> תיק מודל הנתונים של העמותה, בשבעה חלקים.</li>
</ol></div>
</article>
<article class="lec" id="lesson-5">
<div class="lec-head"><div class="lec-n">5</div><div><h3>לקבץ, לחבר, לבדוק ולהפוך למסך</h3><div class="sub">מפגש {n(5)} · {n(5)} שעות · 21.12.2026</div></div></div>
<div class="lec-body">
<div><h4>מה עושים במפגש</h4><ul class="learn">
<li>ממשיכים מנקודת העצירה של מפגש {n(4)}: הלוח של אולאף, שבע שאלות שנענו ושלוש פתוחות</li>
<li>חלק {n(1)}, לקבץ: GROUP BY ו-HAVING, שגיאה שקטה ושגיאה רועשת, ושאילתה בתוך שאילתה</li>
<li>חלק {n(2)}, לחבר טבלאות לפי המסלולים בתרשים: JOIN, החשבונית של כל שולחן, שלוש טבלאות וכינוי לטבלה</li>
<li>חלק {n(3)}, לבדוק: LEFT JOIN, שורות שמוכפלות בשקט, סכום בקרה ורשימת בדיקה לכל שאילתה</li>
<li>חלק {n(4)}, להחליט: באיזו משמרת חוזרות יותר מנות, ושאלה עמומה: ממוצע של מה?</li>
<li>התוצר: הלוח של אולאף מלא, עשר שאלות עם תשובות בדוקות</li>
<li>חלק {n(5)}, מהלוח למסך: סיפור משתמש, תנאי קבלה בתבנית בהינתן, כאשר, אז, בדיקת קבלה וטבלת עקיבות</li>
<li>חלק {n(6)}, שלם או כלום: הזמנה שנשמרה חצי, ועסקה עם BEGIN, COMMIT ו-ROLLBACK</li>
</ul>
<div class="rec1" id="rec-5"><h4>הקלטת המפגש</h4>{rec(5, True)}</div>
</div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-5/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש</b><span class="d">{n(DK[5])} שקפים ו-{n(AK[5])} פעילויות בשישה חלקים: כל שאילתה רצה באמת, תמונות שזזות קליק אחר קליק, סקר ידיים לפני כל הרצה, שלושה מקרים אמיתיים מהעולם, והפעלה קצרה במסד אחרי כל נושא.</span></span></a>
<a class="lk p" href="lab/?m=H1" target="_blank" rel="noopener"><span class="e">⚡</span><span><b>הפעלות במסד: מסלול ״הפעלות מפגש 5״</b><span class="d">תשע הפעלות קצרות, לפי הסדר של המצגת: קיבוץ, צירופים, החשבונית, ממוצע לשורה או לחשבון, ובדיקת קבלה לאריח. בכיתה, המרצה מכריז על מספר ההפעלה.</span></span></a>
<a class="lk p" href="lab/?m=F7" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>מעבדת SQL: מסלול ״השאלות של אולאף״</b><span class="d">F7 עד F12: הסיכומים, הצירופים והבדיקות, על אותו שבוע של הזמנות.</span></span></a>
<a class="lk s" href="lectures/lecture-5/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד: הגדרות, כל שאילתה עם התוצאה שלה, ההפעלות, הפעילויות עם התשובות, ומילון מושגים.</span></span></a>
</div></div>
<div class="grp"><h5>2. תרגול</h5><div class="links">
<a class="lk p" href="lectures/lecture-5/presentation.html#q-open"><span class="e">✍️</span><span><b>תרגילים מסכמים, בתוך המצגת</b><span class="d">תשע משימות על המסד של עמותת ״יד שנייה״, מהקל אל הקשה, עם הסבר לכל תשובה.</span></span></a>
</div></div>
</div>
</div>
</article>
<article class="lec" id="lesson-6">
<div class="lec-head"><div class="lec-n">6</div><div><h3>לאן נעלם הדג?</h3><div class="sub">מפגש {n(6)} · {n(5)} שעות · 28.12.2026</div></div></div>
<div class="lec-body">
<div><h4>מה עושים במפגש</h4><ul class="learn">
<li>חלק {n(1)}, COMMIT ו-ROLLBACK: הקוד המלא שורה אחר שורה, מה המטבח רואה בכל רגע, ומי מחליט בין שמירה לביטול</li>
<li>חלק {n(2)}, לבחור: לאולאף ערב גדול בעוד 15 ימי עבודה, ורשימת בקשות של 43. מה נכנס ומה מחכה</li>
<li>חלק {n(3)}, לתכנן: משימות, אומדן, המסלול הקריטי, סיכונים ומעקב</li>
<li>חלק {n(4)}, שינוי באמצע: כמה הוא עולה, מי מחליט, ואיך עונים</li>
<li>חלק {n(5)}, להוכיח ולעלות: בדיקות, מקרי קצה, ערב ניסוי, תוכנית גיבוי והחלטה</li>
<li>חלק {n(6)}, התוצר: תוכנית עבודה בעמוד אחד, ותרגול על העמותה</li>
<li>שני מקרים אמיתיים, עם קישור למקור: Hershey ו-Knight Capital</li>
</ul>
<div class="rec1" id="rec-6"><h4>הקלטת המפגש</h4>{rec(6, True)}</div>
</div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-6/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש</b><span class="d">{n(DK[6])} שקפים ו-{n(AK[6])} פעילויות, משחק תקציב ומשחק עיכובים: COMMIT ו-ROLLBACK צעד אחר צעד, ומבקשה לתוכנית עבודה בעמוד אחד.</span></span></a>
<a class="lk x" href="lab/tx.html" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>הטיוטה של לידיה: סביבת תרגול</b><span class="d">שני מסכים ומסד אמיתי: לוחצים BEGIN, COMMIT ו-ROLLBACK, ורואים מה המטבח רואה.</span></span></a>
<a class="lk s" href="lectures/lecture-6/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF)</b><span class="d">כל תוכן המצגת במסמך אחד, עם ההגדרות והתשובות.</span></span></a>
</div></div>
</div>
</div>
</article>

<article class="lec" id="lesson-7">
<div class="lec-head"><div class="lec-n">7</div><div><h3>נשאר דג אחד, ושלושה לחצו ״שלח״ <span class="draft">טיוטה</span></h3><div class="sub">מפגש {n(7)} · טיוטה לקראת המפגש, עשויה להשתנות</div></div></div>
<div class="lec-body">
<div><h4>מה עושים במפגש</h4><ul class="learn">
<li>חלק {n(1)}, טריגר: המסד מעדכן את המלאי לבד, רושם מי שינה מחיר, ואיפה זה מסתבך</li>
<li>חלק {n(2)}, הדג האחרון: שלושה לוחצים באותה שנייה, וכלל אחד שעוצר את השניים שאיחרו</li>
<li>חלק {n(3)}, פרוצדורה: פקודה אחת לשלושה מסכים, ומי רשאי להפעיל אותה</li>
<li>חלק {n(4)}, מאזן עומסים: תור שגדל, שרת שנופל, סל שנעלם, וכמה שרתים באמת צריך</li>
<li>חלק {n(5)}, הערב כולו: חמישה ימי עבודה, מה בונים קודם ומה יכול לחכות</li>
<li>חלק {n(6)}, התוצר: כרטיס אפיון, בקשה לעוזר AI, חמש בדיקות שרצות לבד, ותרגול על העמותה</li>
<li>ארבעה מקרים אמיתיים, עם קישור למקור: מנו ספנות, Ticketmaster, AWS ו-Stack Overflow</li>
</ul></div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-7/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש (טיוטה)</b><span class="d">{n(DK[7])} שקפים ו-{n(AK[7])} פעילויות: ערב אחד בביסטרו, מהדג הראשון ועד השרת הרביעי.</span></span></a>
<a class="lk x" href="lab/rush.html" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>הערב של הדג: סביבת תרגול</b><span class="d">שש משימות על PostgreSQL אמיתי בדפדפן: טריגר, כלל, פרוצדורה, וקוד של עוזר AI שנבדק לבד.</span></span></a>
<a class="lk x" href="lab/lb.html" target="_blank" rel="noopener"><span class="e">🚦</span><span><b>מאזן העומסים: סביבת תרגול</b><span class="d">חמש משימות: לחלק בקשות, להפיל שרת, למצוא בית לסל, ולבחור מה בונים בחמישה ימים.</span></span></a>
<a class="lk s" href="lectures/lecture-7/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF, טיוטה)</b><span class="d">כל תוכן המצגת במסמך אחד, עם הקוד, ההגדרות והתשובות.</span></span></a>
</div></div>
<div class="grp"><h5>2. לבית</h5><div class="links">
<a class="lk x" href="lab/rush.html?m=6" target="_blank" rel="noopener"><span class="e">✍️</span><span><b>המטלה: חבילות המזון של ״יד שנייה״</b><span class="d">כותבים בקשה, מדביקים את הקוד שחזר, וחמש בדיקות אומרות מה חסר.</span></span></a>
<a class="lk r" href="lab/bistro-rush.sql" download><span class="e">🗄️</span><span><b>כל הקוד של הביסטרו (SQL)</b><span class="d">קובץ אחד לפרויקט ניסוי. כל הנתונים בדויים.</span></span></a>
</div></div>
</div>
</div>
</article>

<article class="lec" id="lesson-8">
<div class="lec-head"><div class="lec-n">8</div><div><h3>האתר ער, והמסד הלך לישון <span class="draft">טיוטה ראשונית</span></h3><div class="sub">מפגש {n(8)} · טיוטה ראשונית, תשתנה לפני המפגש</div></div></div>
<div class="lec-body">
<div><h4>מה עושים במפגש</h4><ul class="learn">
<li>חלק {n(1)}, לצאת מהבר: כמה שיחות מתפספסות בלילה, למה המסד עובר לענן, וגיבוי שבאמת אפשר לשחזר</li>
<li>חלק {n(2)}, מסד בענן: הטבלאות, הכללים, וקובץ של הזמנות ישנות שנטען בלי ללכלך</li>
<li>חלק {n(3)}, מלחיצה לשורה: מה עובר מהטלפון לשרת, מהשרת למסד, ובחזרה</li>
<li>חלק {n(4)}, השולחן האחרון: במה שולחן שונה מדג, ומה קורה כשסועדת לוחצת פעמיים</li>
<li>חלק {n(5)}, הדלת: מפתח גלוי, מפתח סודי, ומי רואה איזו שורה</li>
<li>חלק {n(6)}, לאוויר: מפרט בעמוד אחד, בדיקות, פתיחה הדרגתית וניטור, ותרגול על העמותה</li>
<li>שני מקרים אמיתיים, עם קישור למקור: GitLab ו-Moltbook</li>
</ul></div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-8/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש (טיוטה ראשונית)</b><span class="d">{n(DK[8])} שקפים ו-{n(AK[8])} פעילויות: ממסד בענן, דרך הלחיצה של סועדת, ועד הלילה הראשון באוויר.</span></span></a>
<a class="lk x" href="lab/site.html" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>מהלחיצה לשורה: סביבת תרגול</b><span class="d">טלפון, שרת ומסד על מסך אחד. חמש משימות, מהזמנה פשוטה ועד אורח סקרן.</span></span></a>
<a class="lk s" href="lectures/lecture-8/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF, טיוטה ראשונית)</b><span class="d">כל תוכן המצגת במסמך אחד, עם ההגדרות והתשובות.</span></span></a>
</div></div>
<div class="grp"><h5>2. לבית</h5><div class="links">
<a class="lk r" href="lab/bistro-reservations.sql" download><span class="e">🗄️</span><span><b>קובץ הטבלאות (SQL)</b><span class="d">מריצים בפרויקט ניסוי חינמי בענן. כל הנתונים בדויים.</span></span></a>
<a class="lk r" href="lab/bookings.csv" download><span class="e">📋</span><span><b>קובץ ההזמנות (CSV)</b><span class="d">שמונה שורות מהמחברת. חלקן שגויות, בכוונה.</span></span></a>
</div></div>
</div>
</div>
</article>

<article class="lec" id="lesson-9">
<div class="lec-head"><div class="lec-n">9</div><div><h3>312 הודעות, ואחת על אפיפן <span class="draft">טיוטה</span></h3><div class="sub">מפגש {n(9)} · טיוטה לקראת המפגש, עשויה להשתנות</div></div></div>
<div class="lec-body">
<div><h4>מה עושים במפגש</h4><ul class="learn">
<li>חלק {n(1)}, 312 הודעות: מה מספיק לפתור בכלל או בשאילתה, ומתי צריך מודל שפה</li>
<li>חלק {n(2)}, בתוך המודל: המילה הבאה, חלון ההקשר, אסימונים וטמפרטורה, ומה זה אומר לתכנון</li>
<li>חלק {n(3)}, מטקסט לשורה: רשימה סגורה, ציטוט, ומסד שדוחה תשובה לא תקינה</li>
<li>חלק {n(4)}, כמה הוא טוב: 40 הודעות מתויגות, פספוס מול אזעקת שווא, סף, והאדם שמאשר</li>
<li>חלק {n(5)}, מחיר ופרטיות: כמה זה עולה, מה יוצא מהארגון, ענן מול מקומי, והזרקת הוראות</li>
<li>חלק {n(6)}, לתת לו לעבוד: שבוע צל, נוהל ביקורת בעמוד אחד, ותרגול על העמותה</li>
<li>שני מקרים אמיתיים, עם קישור למקור: Klarna וסמסונג</li>
</ul></div>
<div><h4>חומרי המפגש</h4>
<div class="grp"><h5>1. במפגש</h5><div class="links">
<a class="lk p" href="lectures/lecture-9/presentation.html"><span class="e">🖥️</span><span><b>מצגת המפגש (טיוטה)</b><span class="d">{n(DK[9])} שקפים ו-{n(AK[9])} פעילויות: מודל שפה שממיין הודעות של סועדים, ואנשים שקובעים מתי מאמינים לו.</span></span></a>
<a class="lk x" href="lab/desk.html" target="_blank" rel="noopener"><span class="e">🧪</span><span><b>שולחן הבקרה: סביבת תרגול</b><span class="d">ארבע משימות: המילה הבאה, מהודעה לשורה, קביעת סף ומחשבון עלות. תשובות המודל הוכנו מראש להדגמה.</span></span></a>
<a class="lk s" href="lectures/lecture-9/summary.pdf" target="_blank" rel="noopener"><span class="e">📄</span><span><b>סיכום המפגש (PDF, טיוטה)</b><span class="d">כל תוכן המצגת במסמך אחד, עם ההגדרות והתשובות.</span></span></a>
</div></div>
<div class="grp"><h5>2. לבית</h5><div class="links">
<a class="lk r" href="lab/messages.csv" download><span class="e">📋</span><span><b>40 הודעות מסווגות (CSV)</b><span class="d">לתרגול, למי שרוצה לבדוק מודל לפני שעובדים על הפרויקט שלו. הטקסט בדוי.</span></span></a>
</div></div>
</div>
</div>
</article>

{ups}
</section>
<footer>ד״ר שי צבאן · הטכניון, היחידה ללימודי חוץ · פניות במייל: <a href="mailto:shay.tsaban@gmail.com">shay.tsaban@gmail.com</a>, עם שם המוסד ושם הקורס</footer>
</main>
</body>
</html>
"""
for bad in ('—', '־', '–'):
    assert bad not in html, bad
open(os.path.join(H, '..', 'index.html'), 'w', encoding='utf8').write(html)
print('hub', len(html), 'slides', NS, 'activities', NA)
