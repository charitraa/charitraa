"""Static Developer OS pieces: header, footer, about panel, social link buttons, technology inventory.
Content is the developer's real profile text (from the previous README); nothing here is generated from guesses."""
import math
from ds import (W, H1, H2, H3, BODY, SMALL, MICRO, text, tspans, rect, chip, width, icon, window, svg, delay, grid, dots, esc)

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
    css = ('.orbit{transform-origin:704px 222px;animation:spin 90s linear infinite}'
           '.orbit2{transform-origin:704px 222px;animation:spin 140s linear infinite reverse}')
    b = (f'<clipPath id="hc"><rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="13"/></clipPath><g clip-path="url(#hc)">{grid(W, h, 52)}'
         f'<rect width="{W}" height="52" fill="{{surface}}"/><path d="M0 52.5H{W}" stroke="{{border}}"/></g>' + dots())
    b += text(78, 31, 'charitra@kathmandu: ~', 13, 'dim', mono=True)
    b += (f'<g class="fade"><circle cx="{W - 24 - width("init profile.sys ok", 12, True) - 12:.0f}" cy="27" r="3.5" fill="{{accent}}"/></g>'
          + text(W - 24, 31, 'init profile.sys ok', 12, 'muted', 'end', mono=True))
    # right: abstract engineering visual, slow orbits with connected nodes
    cx, cy = 704, 222
    v = ''
    for r, dash in ((112, '1 6'), (82, 'none'), (50, '2 5')):
        v += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{{border}}" stroke-dasharray="{dash}"/>'
    nodes = [(112, 18), (112, 140), (112, 262), (82, 78), (82, 205), (82, 320), (50, 0), (50, 170)]
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for r, a in nodes]
    links = [(0, 3), (3, 6), (6, 7), (7, 4), (4, 1), (1, 4), (2, 5), (5, 0), (6, 5)]
    o1 = ''.join(f'<path d="M{pts[i][0]:.1f} {pts[i][1]:.1f}L{pts[j][0]:.1f} {pts[j][1]:.1f}" stroke="{{border}}"/>' for i, j in links)
    o1 += ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 if k % 3 else 5.5}" fill="{{bg}}" stroke="{{{"accent" if k in (0, 4, 6) else "dim"}}}" stroke-width="1.6"/>'
                  for k, (x, y) in enumerate(pts))
    v += f'<g class="orbit">{o1}</g>'
    v += f'<g class="orbit2"><circle cx="{cx + 82}" cy="{cy}" r="2.5" fill="{{accent}}"/></g>'
    v += f'<circle cx="{cx}" cy="{cy}" r="22" fill="{{surface}}" stroke="{{accent}}" stroke-width="1.5"/>'
    v += text(cx, cy + 5, '{ }', 15, 'accent', 'middle', mono=True, weight=700)
    b += f'<g class="fade" style="{delay(.6)}">{v}</g>'
    # left: name block
    X = 48
    b += f'<g class="rise">' + text(X, 112, '> hello, world. I am', 14, 'accent', mono=True) + '</g>'
    b += f'<g class="rise" style="{delay(.15)}">' + text(X - 3, 176, NAME, 56, 'ink', weight=800, ls=-1.2) + '</g>'
    b += f'<g class="rise" style="{delay(.3)}">'
    b += text(X, 214, ROLE, 20, 'ink', weight=600)
    pw = width(ROLE, 20) + 18
    b += icon('pin', X + pw, 199, 17, 'muted') + text(X + pw + 22, 213, PLACE, 15, 'dim')
    b += text(X, 244, TAGLINE, 15, 'accent', mono=True, weight=600) + '</g>'
    x = X; ch = ''
    for f in FOCUS:
        c, w = chip(x, 262, f, 'elev', 'ink', 12, True, 11, 26); ch += c; x += w + 8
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
    b = (f'<clipPath id="fc"><rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="13"/></clipPath><g clip-path="url(#fc)">{grid(W, h, 0)}</g>')
    b += f'<g class="fade">' + tspans(40, 52, [('> ', 'accent'), ('echo ', 'dim'), ('"Always building something."', 'ink')], 15, weight=600) + '</g>'
    b += f'<g class="fade" style="{delay(.5)}">' + text(40, 82, 'Open to ideas, collaboration and interesting problems.', BODY, 'dim') + '</g>'
    b += f'<g class="fade" style="{delay(1.0)}">' + tspans(40, 118, [('charitra@kathmandu', 'accent'), (':~$ ', 'muted'), ('exit 0', 'ink')], 13) + '</g>'
    cx = 40 + width('charitra@kathmandu:~$ exit 0', 13, True) + 6
    b += f'<rect class="blink" x="{cx:.0f}" y="107" width="8" height="14" fill="{{accent}}"/>'
    b += text(W - 40, 118, 'EOF', 12, 'muted', 'end', mono=True)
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
        g = text(48, y, k.upper() if k else '', MICRO, 'muted', mono=True, weight=600, ls=.6)
        g += text(200, y, v, 15 if k == 'name' else BODY, 'accent' if k == 'contact' else 'ink', mono=k == 'contact', weight=700 if k == 'name' else 400)
        if k and i:
            g = f'<path d="M48 {y - 20}H{W - 48}" stroke="{{border}}" stroke-dasharray="2 4"/>' + g
        b += f'<g class="rise" style="{delay(.05 * i)}">{g}</g>'
        y += 30
    b += f'<path d="M32 74V{y - 22}" stroke="{{accent}}" stroke-width="2"/>'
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
        w, h = int(max(176, 68 + max(width(label, 14), width(detail, 11, True)))), 56
        b = rect(.5, .5, w - 1, h - 1, 12, 'surface', 'border') + icon(ic, 16, 16, 24, 'accent')
        b += text(52, 25, label, 14, 'ink', weight=700) + text(52, 42, detail, 11, 'dim', mono=True)
    else:
        w = int(56 + width(label, 13)); h = 40
        b = rect(.5, .5, w - 1, h - 1, 10, 'bg', 'border') + icon(ic, 14, 11, 18, 'dim') + text(40, 25, label, 13, 'dim', weight=600)
    return svg(w, h, label, f'{label} link' + (f': {detail}' if detail else ''), b, card=False)


STACK = [
    ('Languages', ['C', 'Python', 'JavaScript', 'TypeScript', 'PHP', 'Dart', 'HTML', 'CSS']),
    ('Frameworks & libraries', ['Django', 'React', 'Node.js', 'Express', 'Flutter', 'Bootstrap', 'WordPress', 'Three.js']),
    ('Databases', ['MySQL', 'MongoDB', 'SQLite']),
    ('Environment', ['Git', 'GitHub Actions', 'Linux', 'Kali', 'VS Code']),
]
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
            w = 42 + width(it, 13)
            if x + w > W - 40 and cur:
                lines.append(cur); cur, x = [], CX
            cur.append((it, x, w)); x += w + 8
        lines.append(cur); rows.append((cat, lines))
    h = y0 + sum(len(l) * 40 + 18 for _, l in rows) + 20
    b = ''; y = y0; n = 0
    for ri, (cat, lines) in enumerate(rows):
        if ri:
            b += f'<path d="M{LX} {y - 12}H{W - LX}" stroke="{{border}}"/>'
        b += text(LX, y + 22, f'0{ri + 1}', MICRO, 'accent', mono=True, weight=700)
        b += text(LX + 26, y + 22, cat.upper(), MICRO, 'dim', mono=True, weight=600, ls=.5)
        for line in lines:
            for it, x, w in line:
                g = rect(x, y + 4, w, 30, 8, 'surface', 'border')
                g += rect(x + 5, y + 9, 22, 20, 5, 'elev', None) + text(x + 16, y + 23, MONOGRAM[it], 9.5, 'accent', 'middle', mono=True, weight=700)
                g += text(x + 34, y + 24, it, 13, 'ink', weight=500)
                b += f'<g class="fade" style="{delay(.03 * n)}">{g}</g>'; n += 1
            y += 40
        y += 18
    desc = '. '.join(f'{c}: {", ".join(i)}' for c, i in STACK) + '.'
    return window(W, h, 'Technology stack', desc, '~ $ cat ~/.stack', f'{sum(len(i) for _, i in STACK)} tools · no skill scores', b)
