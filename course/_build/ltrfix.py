# Reading order (Shay, 21.12.2026): a run of SQL inside Hebrew text, such as COUNT(*) or SUM(returned), is isolated left to right,
# so the asterisk and the brackets never jump to the other side. Runs already in <bdi>, <code> or <pre> are left as they are.
_RUN = re.compile(r"[A-Za-z_][A-Za-z0-9_.*()\s=<>!+\-/,'%]*[A-Za-z0-9_)*]")
_SKIP = ('bdi', 'code', 'pre', 'script', 'style', 'textarea')


def LTRFIX(html):
    if not isinstance(html, str) or '(' not in html and '*' not in html:
        return html
    out, depth = [], 0
    for part in re.split(r'(<[^>]+>)', html):
        if part.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', part)
            if m and m.group(2).lower() in _SKIP and not part.endswith('/>'):
                depth += -1 if m.group(1) else 1
            out.append(part)
        elif depth or not part:
            out.append(part)
        else:
            out.append(_RUN.sub(lambda m: f'<bdi class="en" dir="ltr">{m.group(0)}</bdi>' if ('(' in m.group(0) or '*' in m.group(0)) else m.group(0), part))
    return ''.join(out)


for _s in SL:
    for _k in ('body', 'h', 'q', 'note'):
        if _s.get(_k):
            _s[_k] = LTRFIX(_s[_k])
    if _s.get('learn'):
        _s['learn'] = [LTRFIX(x) for x in _s['learn']]
