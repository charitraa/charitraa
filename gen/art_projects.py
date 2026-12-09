"""Featured projects. Text is from each repository's own description; metadata (language, last push, stars)
comes from the GitHub API on every build. The NepLang code is copied from examples/functions.np in the repo."""
import datetime as dt, re
from ds import W, text, tspans, rect, chip, width, icon, window, svg, delay

CW, CH = 412, 236          # small card: two per table row

NEPLANG_CODE = ['kaam factorial(n) {', '    yedi n <= 1 {', '        farkau 1', '    }', '    farkau n * factorial(n - 1)', '}', '',
                'vana(factorial(6))']
NEP_KW = {'kaam', 'yedi', 'farkau', 'vana', 'natara', 'jabasamma', 'ko_lagi'}

PROJECTS = [   # key, number, title, icon, repos (for metadata), lines, tags
    ('erp', '02', 'EducationERP', 'layers', ['EducationERPApi', 'EducationERPAdmin', 'EducationERPStudent'],
     ['Modular school ERP: students, academics,', 'finance and HR. A Django REST API, a', 'TypeScript admin portal and a Flutter app.'],
     ['Django', 'TypeScript', 'Flutter']),
    ('security', '03', 'CyberSecurityCourses', 'shield', ['CyberSecurityCourses'],
     ['Level up and forge your path to victory', 'as a Penetration Tester.'], ['penetration testing', 'HTML']),
    ('blog', '04', 'Mindful Blog', 'pen', ['Blog_Server'],
     ['Full-stack blog with a Django REST backend', 'and a daily, AI-written post that', 'publishes itself.'], ['Django REST', 'automation']),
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
    b = text(40, 94, '01', 12, 'accent', mono=True, weight=700) + text(66, 94, 'FLAGSHIP · LANGUAGE DESIGN', 11, 'muted', mono=True, weight=600, ls=.6)
    b += text(38, 140, 'NepLang', 40, 'ink', weight=800, ls=-1)
    lines = ['A small programming language for Nepali', 'developers. Keywords are romanized Nepali', 'words; technical ideas stay in plain English.']
    for i, l in enumerate(lines):
        b += text(40, 172 + i * 21, l, 14, 'dim')
    kw = [('vana', 'print'), ('yedi', 'if'), ('natara', 'else'), ('kaam', 'function'), ('farkau', 'return')]
    x, y = 40, 236
    for k, v in kw:
        w = width(f'{k} = {v}', 11.5, True) + 18
        if x + w > 410: x, y = 40, y + 30
        c, w = chip(x, y, f'{k} = {v}', 'elev', 'ink', 11.5, True, 9, 24); b += c; x += w + 6
    tag = ' · '.join(['C', 'interpreter'] + ([f'pushed {fmt_date(m["last"])}'] if m else []))
    b += text(40, h - 24, tag, 11.5, 'muted', mono=True)
    # code panel (real file)
    px, py, pw, ph = 440, 76, 372, 222
    b += rect(px, py, pw, ph, 10, 'surface', 'border') + f'<path d="M{px} {py + 32}H{px + pw}" stroke="{{border}}"/>'
    b += text(px + 16, py + 21, 'examples/functions.np · excerpt', 11.5, 'dim', mono=True)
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
            s += f'<path d="M{x + 60} {y + 34}V{y + 48}H{bx + 20}V{y + 62}" fill="none" stroke="{{border}}"/>'
    elif key == 'security':
        for i in range(4):
            for j in range(3):
                s += rect(x + 14 + i * 24, y + 10 + j * 24, 16, 16, 3, 'accent' if (i, j) in ((1, 1), (2, 0)) else 'elev', None)
        s += f'<path d="M{x + 8} {y + 92}H{x + 112}" stroke="{{border}}" stroke-dasharray="2 4"/>'
    elif key == 'blog':
        for i, w in enumerate((92, 78, 88, 54)):
            s += rect(x + 14, y + 14 + i * 16, w, 6, 3, 'elev' if i else 'accent', None)
        s += icon('pen', x + 84, y + 64, 24, 'dim')
    elif key == 'scripts':
        for i in range(4):
            s += rect(x + 18 + i * 8, y + 4 + i * 10, 60, 66, 6, 'surface' if i < 3 else 'elev', 'border')
        s += text(x + 72, y + 64, '.py', 11, 'accent', 'middle', mono=True, weight=700)
    elif key == 'portfolio':
        s += rect(x + 8, y + 8, 104, 76, 8, 'surface', 'border') + f'<path d="M{x + 8} {y + 22}H{x + 112}" stroke="{{border}}"/>'
        s += rect(x + 18, y + 32, 44, 8, 4, 'accent', None) + rect(x + 18, y + 46, 76, 5, 2.5, 'elev', None) + rect(x + 18, y + 58, 60, 5, 2.5, 'elev', None)
    return s


def card(D, p):
    key, num, title, ic, repos, lines, tags = p
    m = meta(D, repos)
    b = rect(.5, .5, CW - 1, CH - 1, 14, 'bg', 'border')
    b += text(24, 36, num, 12, 'accent', mono=True, weight=700) + icon(ic, 50, 20, 20, 'dim')
    b += ill(key, CW - 144, 18)
    b += text(24, 92, title, 21, 'ink', weight=800, ls=-.3)
    for i, l in enumerate(lines):
        b += text(24, 120 + i * 19, l, 13, 'dim')
    x = 24
    for t in tags:
        c, w = chip(x, CH - 66, t, 'elev', 'ink', 11, True, 8, 22); b += c; x += w + 6
    if m:
        info = f'{" · ".join(m["langs"])} · pushed {fmt_date(m["last"])}' + (f' · ★ {m["stars"]}' if m['stars'] else '')
    else:
        info = 'live site · charitrashrestha.com.np'
    b += f'<path d="M24 {CH - 34}H{CW - 24}" stroke="{{border}}"/>' + text(24, CH - 14, info, 11, 'muted', mono=True)
    desc = f'{title}: ' + ' '.join(lines) + ' ' + ', '.join(tags) + '. ' + info
    return svg(CW, CH, title, desc, b, card=False)


def more(D):
    n = len(D['repos'])
    b = rect(.5, .5, CW - 1, CH - 1, 14, 'surface', 'border') + f'<rect x="12" y="12" width="{CW - 24}" height="{CH - 24}" rx="10" fill="none" stroke="{{border}}" stroke-dasharray="3 5"/>'
    b += text(CW / 2, CH / 2 - 8, f'+ {n} public repositories', 18, 'ink', 'middle', weight=700)
    b += text(CW / 2, CH / 2 + 18, '~ $ ls ~/projects --all', 12.5, 'accent', 'middle', mono=True)
    return svg(CW, CH, 'All repositories', f'{n} public repositories on GitHub', b, card=False)
