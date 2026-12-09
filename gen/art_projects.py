"""Featured projects. Text is from each repository's own description; metadata (language, last push, stars)
comes from the GitHub API on every build. The NepLang code is copied from examples/functions.np in the repo."""
import datetime as dt, re
from ds import SH, PASTELS, W, text, tspans, rect, chip, width, icon, window, svg, delay

CW, CH = 412, 250          # small card: two per table row

NEPLANG_CODE = ['kaam factorial(n) {', '    yedi n <= 1 {', '        farkau 1', '    }', '    farkau n * factorial(n - 1)', '}', '',
                'vana(factorial(6))']
NEP_KW = {'kaam', 'yedi', 'farkau', 'vana', 'natara', 'jabasamma', 'ko_lagi'}

PROJECTS = [   # key, number, title, icon, repos (for metadata), lines, tags
    ('erp', '02', 'EducationERP', 'layers', ['EducationERPApi', 'EducationERPAdmin', 'EducationERPStudent'],
     ['Modular school ERP: students, academics,', 'finance and HR. A Django REST API, a', 'TypeScript admin portal and a Flutter app.'],
     ['Django', 'TypeScript', 'Flutter']),
    ('security', '03', 'CyberSecurityCourses', 'shield', ['CyberSecurityCourses'],
     ['Level up and forge your path to victory', 'as a Penetration Tester.'], ['penetration testing', 'HTML']),
    ('blog', '04', 'Marginalia', 'pen', ['Marginalia', 'Blog_Server'],
     ['Notes in the margins. A full-stack publishing platform: a React + TypeScript frontend where readers',
      'browse stories and writers draft and publish, on a Django REST API.'], ['React', 'TypeScript', 'Django REST']),
    ('scripts', '05', 'Python Scripts', 'terminal', ['Python_Script'],
     ['A collection of Python scripts that grows', 'every day, generated with the Gemini API', 'and sorted by category automatically.'], ['Python', 'Gemini API']),
    ('portfolio', '06', 'Personal Portfolio', 'window', [],
     ['charitrashrestha.com.np: projects, writing', 'and contact, built with TypeScript.'], ['TypeScript', 'React']),
]


def meta(D, names):
    rs = [r for r in D['repos'] if r['name'] in names]
    if not rs:
        return None
    last = max(r['pushedAt'] for r in rs)[:10]
    langs = []
    for r in rs:
        L = (r.get('primaryLanguage') or {}).get('name')
        if L and L not in langs: langs.append(L)
    return dict(last=last, langs=langs, stars=sum(r['stargazerCount'] for r in rs))


def fmt_date(d):
    return dt.date.fromisoformat(d).strftime('%d %b %Y')


def neplang(D):
    h = 344
    m = meta(D, ['NepLang'])
    b = text(40, 94, '01', 12, 'accent', mono=True, weight=700) + text(66, 94, 'FLAGSHIP · LANGUAGE DESIGN', 11, 'accent', weight=600, ls=1.2)
    b += text(38, 142, 'NepLang', 44, 'ink', weight=800)
    lines = ['A small programming language for Nepali', 'developers. Keywords are romanized Nepali', 'words; technical ideas stay in plain English.']
    for i, l in enumerate(lines):
        b += text(40, 172 + i * 21, l, 14, 'dim')
    kw = [('vana', 'print'), ('yedi', 'if'), ('natara', 'else'), ('kaam', 'function'), ('farkau', 'return')]
    x, y = 40, 236
    for k, v in kw:
        w = width(f'{k} = {v}', 11.5, True) + 18
        if x + w > 410: x, y = 40, y + 30
        c, w = chip(x, y, f'{k} = {v}', 'yellow', 'ink', 11.5, True, 9, 24); b += c; x += w + 6
    tag = ' · '.join(['C', 'interpreter'] + ([f'pushed {fmt_date(m["last"])}'] if m else []))
    b += text(40, h - 24, tag, 11.5, 'muted', mono=True)
    # code panel (real file)
    px, py, pw, ph = 440, 76, 366, 222
    b += rect(px, py, pw, ph, 3, 'surface', 'border', sw=2, shadow=4) + rect(px, py, pw, 32, 3, 'cyan', 'border', sw=2)
    b += text(px + 16, py + 21, 'examples/functions.np · excerpt', 11.5, 'ink', mono=True)
    for i, l in enumerate(NEPLANG_CODE):
        out = []
        for mt in re.finditer(r'[A-Za-z_]+|\d+|\s+|.', l):
            s = mt.group(0)
            tok = 'accent' if s in NEP_KW else 'ink' if s.isdigit() or s == 'factorial' else 'dim'
            out.append((s, tok))
        b += f'<g class="fade" style="{delay(.4 + i * .12)}">' + text(px + 16, py + 58 + i * 20, f'{i + 1}', 11, 'muted', mono=True) + tspans(px + 42, py + 58 + i * 20, out, 12.5) + '</g>'
    b += text(px + pw - 16, py + ph - 14, '→ 720', 12, 'accent', 'end', mono=True, weight=700)
    desc = ('NepLang: a programming language for Nepali developers written in C, with romanized Nepali keywords '
            '(vana print, yedi if, natara else, kaam function, farkau return). Example from examples/functions.np: '
            + ' '.join(x.strip() for x in NEPLANG_CODE if x.strip()))
    return window(W, h, 'NepLang', desc, '~ $ ls ~/projects --featured', 'github.com/charitraa/NepLang', b)


def ill(key, x, y):
    """small project illustration, 120x96, top-right of the card"""
    s = ''
    if key == 'erp':      # three apps around one API
        s += rect(x + 40, y + 8, 40, 26, 6, 'elev', 'accent') + text(x + 60, y + 25, 'API', 9.5, 'accent', 'middle', mono=True, weight=700)
        for i, lab in enumerate(('ADM', 'APP')):
            bx = x + 6 + i * 70
            s += rect(bx, y + 62, 40, 26, 6, 'surface', 'border') + text(bx + 20, y + 79, lab, 9.5, 'dim', 'middle', mono=True, weight=700)
            s += f'<path d="M{x + 60} {y + 34}V{y + 48}H{bx + 20}V{y + 62}" fill="none" stroke="{{line}}"/>'
    elif key == 'security':
        for i in range(4):
            for j in range(3):
                s += rect(x + 14 + i * 24, y + 10 + j * 24, 16, 16, 3, 'accent' if (i, j) in ((1, 1), (2, 0)) else 'elev', None)
        s += f'<path d="M{x + 8} {y + 92}H{x + 112}" stroke="{{line}}" stroke-dasharray="2 4"/>'
    elif key == 'blog':
        for i, w in enumerate((92, 78, 88, 54)):
            s += rect(x + 14, y + 14 + i * 16, w, 6, 3, 'elev' if i else 'accent', None)
        s += icon('pen', x + 84, y + 64, 24, 'dim')
    elif key == 'scripts':
        for i in range(4):
            s += rect(x + 22 + i * 8, y + 10 + i * 8, 56, 58, 4, 'surface' if i < 3 else 'elev', 'border')
        s += text(x + 74, y + 66, '.py', 11, 'accent', 'middle', mono=True, weight=700)
    elif key == 'portfolio':
        s += rect(x + 8, y + 8, 104, 76, 8, 'surface', 'border') + f'<path d="M{x + 8} {y + 22}H{x + 112}" stroke="{{line}}"/>'
        s += rect(x + 18, y + 32, 44, 8, 4, 'accent', None) + rect(x + 18, y + 46, 76, 5, 2.5, 'elev', None) + rect(x + 18, y + 58, 60, 5, 2.5, 'elev', None)
    return s


def card(D, p):
    key, num, title, ic, repos, lines, tags = p
    m = meta(D, repos)
    col = {'erp': 'pink', 'security': 'cyan', 'blog': 'yellow', 'scripts': 'green', 'portfolio': 'lavender'}[key]
    b = rect(1.5, 1.5, CW - SH - 3, CH - SH - 3, 4, col, 'border', sw=2.5, shadow=SH)
    b += rect(18, 18, 52, 28, 3, 'surface', 'border', sw=1.5) + text(28, 37, num, 12, 'accent', mono=True, weight=700) + icon(ic, 48, 23, 18, 'ink')
    b += rect(CW - 150, 18, 126, 90, 3, 'surface', 'border', sw=1.5) + ill(key, CW - 147, 15)
    b += text(24, 94, title, min(22, 22 * 222 / width(title, 22, weight=800)), 'ink', weight=800)
    wrapped, cur = [], ''
    for wd in ' '.join(lines).split():
        if cur and width(cur + ' ' + wd, 13.5) > CW - SH - 54:
            wrapped.append(cur); cur = wd
        else:
            cur = (cur + ' ' + wd).strip()
    wrapped.append(cur)
    for i, l in enumerate(wrapped[:3]):
        b += text(24, 130 + i * 18, l, 13.5, 'ink')
    x = 24
    for t in tags:
        c, w = chip(x, CH - 69, t, 'surface', 'ink', 11, True, 8, 22); b += c; x += w + 8
    if m:
        info = f'{" · ".join(m["langs"])} · pushed {fmt_date(m["last"])}' + (f' · ★ {m["stars"]}' if m['stars'] else '')
    else:
        info = 'live site · charitrashrestha.com.np'
    b += f'<path d="M18 {CH - 38}H{CW - SH - 18}" stroke="{{ink}}" stroke-width="1.5"/>' + text(24, CH - 20, info, 11, 'ink', mono=True)
    desc = f'{title}: ' + ' '.join(lines) + ' ' + ', '.join(tags) + '. ' + info
    return svg(CW, CH, title, desc, b, card=False)


def more(D):
    n = len(D['repos'])
    b = rect(1.5, 1.5, CW - SH - 3, CH - SH - 3, 4, 'surface', 'border', sw=2.5, shadow=SH)
    b += f'<rect x="14" y="14" width="{CW - SH - 31}" height="{CH - SH - 31}" rx="3" fill="none" stroke="{{ink}}" stroke-width="1.5" stroke-dasharray="4 5"/>'
    cx, cy = (CW - SH) / 2, (CH - SH) / 2
    b += text(cx, cy - 6, f'+ {n} public repositories', 22, 'ink', 'middle', weight=800)
    b += text(cx, cy + 22, '~ $ ls ~/projects --all', 12.5, 'accent', 'middle', mono=True)
    return svg(CW, CH, 'All repositories', f'{n} public repositories on GitHub', b, card=False)
