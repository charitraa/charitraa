"""Static Developer OS pieces: header, footer, about panel, social link buttons, technology inventory.
Content is the developer's real profile text (from the previous README); nothing here is generated from guesses."""
import base64, json, math
from pathlib import Path
from ds import (SH, PASTELS, W, H1, H2, H3, BODY, SMALL, MICRO, text, tspans, rect, chip, width, icon, window, svg, delay, grid, dots, esc)

NAME = 'Charitra Shrestha'
ROLE = 'Software Developer'
PLACE = 'Kathmandu, Nepal'
TAGLINE = 'Build. Automate. Evolve.'
FOCUS = ['Full-Stack Development', 'Security', 'Automation']
TERMINAL = [('whoami', 'full-stack developer'),
            ('cat now.txt', 'building NepLang, a programming language in Nepali'),
            ('ls ~/stack', 'Django · React · TypeScript · Flutter'),
            ('grep -r interests', 'AI-powered content automation · Linux · web security')]


def header():
    h = 400
    css = ''
    b = (f'<clipPath id="hc"><rect x="3" y="3" width="{W - SH - 6}" height="{h - SH - 6}" rx="3"/></clipPath><g clip-path="url(#hc)">{grid(W, h, 52)}'
         f'<rect width="{W}" height="52" fill="{{surface}}"/></g><path d="M2.75 52.5H{W - SH - 1.25}" stroke="{{ink}}" stroke-width="2"/>' + dots())
    b += text(86, 32, 'charitra@kathmandu: ~', 13, 'ink', mono=True)
    b += (f'<g class="fade"><circle cx="{W - SH - 22 - width("init profile.sys ok", 12, True) - 12:.0f}" cy="28" r="3.5" fill="{{accent}}"/></g>'
          + text(W - SH - 22, 32, 'init profile.sys ok', 12, 'muted', 'end', mono=True))
    # right: the developer's own animated illustration (gen/assets/header.gif), embedded so it works inside <img>
    gif = base64.b64encode((Path(__file__).parent / 'assets' / 'header.gif').read_bytes()).decode()
    b += (f'<g class="fade" style="{delay(.5)}"><image x="536" y="68" width="278" height="210" '
          f'href="data:image/gif;base64,{gif}"/></g>')
    # left: name block
    X = 48
    tag, tw = chip(X, 88, 'HELLO, WORLD. MY NAME IS', 'surface', 'ink', 11, False, 12, 26, 3)
    b += f'<g class="rise">{tag}</g>'
    first, last = NAME.split(' ', 1)
    nm = (f'<text x="{X - 2}" y="174" font-size="58" font-weight="800" class="d">'
          f'<tspan fill="{{ink}}">{first} </tspan><tspan fill="{{accent}}">{last}</tspan></text>')
    b += f'<g class="rise" style="{delay(.15)}">{nm}</g>'
    b += f'<g class="rise" style="{delay(.3)}">'
    b += text(X, 212, ROLE, 21, 'ink', weight=700)
    pw = width(ROLE, 21, weight=700) + 18
    b += icon('pin', X + pw, 197, 17, 'accent') + text(X + pw + 22, 211, PLACE, 15, 'dim')
    b += text(X, 242, TAGLINE, 15, 'accent', mono=True, weight=700) + '</g>'
    x = X; ch = ''
    for f, col in zip(FOCUS, ('yellow', 'cyan', 'pink')):
        c, w = chip(x, 260, f, col, 'ink', 12.5, False, 12, 28, 3); ch += c; x += w + 12
    b += f'<g class="rise" style="{delay(.45)}">{ch}</g>'
    # terminal block: lines appear once, slowly; cursor blinks at the end
    y = 318
    for i, (cmd, out) in enumerate(TERMINAL[:2]):
        line = tspans(X, y + i * 22, [('$ ', 'muted'), (cmd, 'dim'), ('  → ', 'muted'), (out, 'ink')], 12.5)
        b += f'<g class="fade" style="{delay(1.0 + i * .9)}">{line}</g>'
    ly = y + 44
    last = tspans(X, ly, [('$ ', 'muted'), (TERMINAL[2][0], 'dim'), ('  → ', 'muted'), (TERMINAL[2][1], 'ink')], 12.5)
    b += f'<g class="fade" style="{delay(2.8)}">{last}</g>'
    cxp = X + width('$ ' + TERMINAL[2][0] + '  → ' + TERMINAL[2][1], 12.5, True) + 6
    b += f'<rect class="blink" x="{cxp:.0f}" y="{ly - 11}" width="8" height="14" fill="{{accent}}"/>'
    desc = (f'{NAME}, {ROLE} in {PLACE}. {TAGLINE} Focus: {", ".join(FOCUS)}. '
            + ' '.join(f'{c}: {o}.' for c, o in TERMINAL))
    return svg(W, h, f'{NAME} · {ROLE}', desc, b, css)


def footer():
    h = 150
    b = (f'<clipPath id="fc"><rect x="3" y="3" width="{W - SH - 6}" height="{h - SH - 6}" rx="3"/></clipPath><g clip-path="url(#fc)">{grid(W, h, 0)}</g>')
    b += f'<g class="fade">' + tspans(40, 52, [('> ', 'accent'), ('echo ', 'dim'), ('"Always building something."', 'ink')], 15, weight=600) + '</g>'
    b += f'<g class="fade" style="{delay(.5)}">' + text(40, 82, 'Open to ideas, collaboration and interesting problems.', 15, 'dim') + '</g>'
    b += f'<g class="fade" style="{delay(1.0)}">' + tspans(40, 118, [('charitra@kathmandu', 'accent'), (':~$ ', 'muted'), ('exit 0', 'ink')], 13) + '</g>'
    cx = 40 + width('charitra@kathmandu:~$ exit 0', 13, True) + 6
    b += f'<rect class="blink" x="{cx:.0f}" y="107" width="8" height="14" fill="{{accent}}"/>'
    b += text(W - SH - 34, 118, 'EOF', 12, 'muted', 'end', mono=True)
    return svg(W, h, 'End of profile', 'Always building something. Open to ideas, collaboration and interesting problems. exit 0.', b)


ABOUT = [('name', 'Charitra Shrestha'),
         ('role', 'Software Developer at YakshaSoft'),
         ('work', 'Web and mobile development'),
         ('education', 'BSc (Hons) Computer Science & Software Engineering'),
         ('', 'University of Bedfordshire'),
         ('focus', 'Full-stack development, web security, automation'),
         ('building', 'NepLang · EducationERP · AI-powered content pipelines'),
         ('off duty', 'Football, music, Linux tutorials on YouTube'),
         ('contact', 'code@charitrashrestha.com.np')]


def about():
    rows = len(ABOUT); h = 96 + rows * 30 + 24
    b = ''
    y = 92
    for i, (k, v) in enumerate(ABOUT):
        g = text(48, y, k.upper() if k else '', MICRO, 'accent', weight=600, ls=1.2)
        g += text(200, y, v, 15 if k == 'name' else BODY, 'accent' if k == 'contact' else 'ink', mono=k == 'contact', weight=700 if k == 'name' else 400)
        if k and i:
            g = f'<path d="M48 {y - 20}H{W - 54}" stroke="{{line}}" stroke-dasharray="2 4"/>' + g
        b += f'<g class="rise" style="{delay(.05 * i)}">{g}</g>'
        y += 30
    b += f'<path d="M32 74V{y - 22}" stroke="{{accent}}" stroke-width="3"/>'
    desc = '; '.join(f'{k}: {v}' if k else v for k, v in ABOUT)
    return window(W, h, 'About Charitra Shrestha', desc, '~ $ cat about.md', 'about.md · 9 lines', b)


LINKS = {  # name: (icon, label, detail, primary)
    'portfolio': ('globe', 'Portfolio', 'charitrashrestha.com.np', True),
    'linkedin': ('linkedin', 'LinkedIn', 'Charitra Shrestha', True),
    'email': ('mail', 'Email', 'code@charitrashrestha.com.np', True),
    'youtube': ('youtube', 'YouTube', '@NooeHack', True),
    'devto': ('dev', 'dev.to', '', False),
    'instagram': ('instagram', 'Instagram', '', False),
    'x': ('x', 'X', '', False),
}


def link_button(key):
    ic, label, detail, primary = LINKS[key]
    if primary:
        red = key == 'portfolio'
        w, h = int(max(176, 72 + max(width(label, 15, weight=700), width(detail, 11, True)))) + 5, 61
        b = rect(1.5, 1.5, w - 7, h - 7, 3, 'accent' if red else 'surface', 'border', sw=2, shadow=4)
        b += icon(ic, 16, 15, 24, 'onaccent' if red else 'ink')
        b += text(52, 25, label, 15, 'onaccent' if red else 'ink', weight=700) + text(52, 42, detail, 11, 'onaccent' if red else 'dim', mono=True)
    else:
        w = int(60 + width(label, 13, weight=600)); h = 43
        b = rect(1.5, 1.5, w - 6, h - 6, 3, 'bg', 'border', sw=1.5, shadow=3) + icon(ic, 14, 10, 18, 'ink') + text(40, 24, label, 13, 'ink', weight=600)
    return svg(w, h, label, f'{label} link' + (f': {detail}' if detail else ''), b, card=False)


STACK = [
    ('Languages', ['C', 'Python', 'JavaScript', 'TypeScript', 'PHP', 'Dart', 'HTML', 'CSS']),
    ('Frameworks & libraries', ['Django', 'React', 'Node.js', 'Express', 'Flutter', 'Bootstrap', 'WordPress', 'Three.js']),
    ('Databases', ['MySQL', 'MongoDB', 'SQLite']),
    ('Environment', ['Git', 'GitHub Actions', 'Linux', 'Kali', 'VS Code']),
]
LOGOS = json.loads((Path(__file__).parent / 'assets' / 'icons.json').read_text())   # Simple Icons (CC0)
MONOGRAM = {'C': 'C', 'Python': 'Py', 'JavaScript': 'JS', 'TypeScript': 'TS', 'PHP': 'Php', 'Dart': 'Dt', 'HTML': '<>', 'CSS': '{}',
            'Django': 'Dj', 'React': 'Re', 'Node.js': 'No', 'Express': 'Ex', 'Flutter': 'Fl', 'Bootstrap': 'Bs', 'WordPress': 'Wp',
            'Three.js': '3D', 'MySQL': 'My', 'MongoDB': 'Mg', 'SQLite': 'Sq', 'Git': 'Gt', 'GitHub Actions': 'GA', 'Linux': 'Lx',
            'Kali': 'Ka', 'VS Code': 'VS'}


def stack():
    y0, rowh = 84, 50; LX, CX = 48, 280
    rows = []
    for cat, items in STACK:            # wrap chips into lines
        lines, cur, x = [], [], CX
        for it in items:
            w = 45 + width(it, 13.5)
            if x + w > W - 46 and cur:
                lines.append(cur); cur, x = [], CX
            cur.append((it, x, w)); x += w + 8
        lines.append(cur); rows.append((cat, lines))
    h = y0 + sum(len(l) * 40 + 18 for _, l in rows) + 20
    b = ''; y = y0; n = 0
    for ri, (cat, lines) in enumerate(rows):
        if ri:
            b += f'<path d="M{LX} {y - 12}H{W - LX - SH}" stroke="{{line}}"/>'
        b += text(LX, y + 22, f'0{ri + 1}', MICRO, 'accent', mono=True, weight=700)
        b += text(LX + 26, y + 22, cat.upper(), MICRO, 'ink', weight=600, ls=1.1)
        for line in lines:
            for it, x, w in line:
                g = rect(x, y + 4, w, 30, 3, 'surface', 'border', sw=1.5, shadow=2)
                g += rect(x + 5, y + 8, 25, 22, 2, PASTELS[ri], 'border', sw=1)
                if it in LOGOS:
                    g += f'<path transform="translate({x + 10:g} {y + 12:g}) scale(.625)" d="{LOGOS[it]}" fill="{{ink}}"/>'
                else:
                    g += text(x + 17.5, y + 23, MONOGRAM[it], 9.5, 'ink', 'middle', mono=True, weight=700)
                g += text(x + 37, y + 24, it, 13.5, 'ink')
                b += f'<g class="fade" style="{delay(.03 * n)}">{g}</g>'; n += 1
            y += 40
        y += 18
    desc = '. '.join(f'{c}: {", ".join(i)}' for c, i in STACK) + '.'
    return window(W, h, 'Technology stack', desc, '~ $ cat ~/.stack', f'{sum(len(i) for _, i in STACK)} tools · no skill scores', b)
