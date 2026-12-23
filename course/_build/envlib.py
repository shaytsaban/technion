# Meetings 6 to 8: an activation slide for the live pages of build_envs.py, and the delay game of the work plan.
def RUNENV(sid, title, h, why, page, mission, predict, steps, done, art='', kick='🧪 הפעלה חיה', btn='🧪 פותחים את הסביבה'):
    """A real environment opens over the slide. steps: (what to do, what we saw); what we saw is revealed by a click after coming back."""
    url = f'../../lab/{page}?m={mission}'
    if MODE == 'pdf':
        S(sid, title, h, f'<p><b>למה:</b> {TX(why)} <b>לפני שמתחילים:</b> {TX(predict)}</p><ol class="steps">' + ''.join(f'<li>{TX(a)} <b>מה רואים:</b> {TX(b)}</li>' for a, b in steps) +
          f'</ol><div class="band ans"><b>השורה התחתונה:</b> {TX(done)}</div><p>הסביבה באתר הקורס: <bdi class="en" dir="ltr">lab/{page}</bdi>, משימה {mission}.</p>')
        return
    NACT[0] += 1
    st = ''.join(f'<div class="estep"><span class="eno">{i + 1}</span><div><b>{TX(a)}</b>' + ST(i + 1, '👁 ' + TX(b), cls='eseen') + '</div></div>' for i, (a, b) in enumerate(steps))
    left = (f'<div class="card envq"><b class="ct">🏪 {TX(why)}</b>{art}<button class="abtn envgo" data-src="{url}&amp;embed=1">{btn}</button>'
            f'<p class="envme">במחשב שלכם: <a href="{url}" target="_blank" rel="noopener">אותה סביבה, בחלון נפרד</a>. חזרה למצגת: Esc</p></div>')
    right = (f'<div class="epred"><b>🤔 לפני שמתחילים:</b> {TX(predict)}</div><div class="esteps">{st}</div>' + ST(len(steps) + 1, f'<b>השורה התחתונה:</b> {TX(done)}', cls='band ans'))
    S(sid, title, h, f'<div class="envs">{left}<div class="envr">{right}</div></div>', kick=KICK(kick), cls='envsl')


def PLUG(*items):
    """The picture on an activation slide: who talks to whom. items: (emoji, name)."""
    return '<div class="plug">' + '<i>⇄</i>'.join(f'<span><em>{e}</em>{TX(t)}</span>' for e, t in items) + '</div>'


def DELAY():
    """The delay game: a click adds a day to a task, and the whole plan moves. Tasks: key, who, name, days, what it waits for."""
    T_ = [('R1', 'רון', 'טבלאות ושמירה בעסקה', 2, ''), ('R2', 'רון', 'מסך הזמנה בטאבלט', 2, 'R1'), ('R3', 'רון', 'מסך מטבח', 3, 'R2'), ('R4', 'רון', 'חשבון לשולחן', 2, 'R3'),
          ('N1', 'נועה', 'בדיקות קבלה', 3, ''), ('N2', 'נועה', 'נוהל פתקים', 1, 'N1'), ('N3', 'נועה', 'הדרכת מלצרים', 2, 'N2'), ('T', 'שניהם', 'ניסוי ערב', 1, 'R4 N3'), ('F', 'רון', 'תיקונים', 2, 'T')]
    rows = ''.join(f'<div class="dgr" data-k="{k}" data-d="{d}" data-p="{p}"><button class="dgb"><small>{w}</small><b>{n}</b><em>+ יום</em></button><div class="dgt"><i></i></div></div>' for k, w, n, d, p in T_)
    return ('<div class="delay" data-cap="15"><div class="dgl"><div class="dgh"><span></span><div>' + ''.join(f'<i>{d}</i>' for d in range(1, 19)) + f'</div></div>{rows}</div>'
            '<div class="dgm"><small>ניסוי הערב</small><div class="dgn" data-o="trial"><b>10</b></div><small>הכול נגמר ביום</small><div class="dgn" data-o="end"><b>12</b></div><small>מרווח שנשאר</small><div class="dgn" data-o="buf"><b>3</b></div>'
            '<button class="bgr">↺ מתחילים מחדש</button></div><ol class="dgq"><li data-q="a">דחו את ניסוי הערב ביום אחד בדיוק.</li><li data-q="b">עכבו משימה ביומיים, בלי להזיז את הניסוי.</li><li data-q="c">הפכו את השרשרת של נועה לקריטית.</li></ol></div>')
