"""Design system for the profile art, matched to charitrashrestha.com.np: cream paper, ink outlines, hard offset
shadows, pastel cards, a red accent, Bricolage Grotesque headings and Jost body text (both embedded as small subsets).

Every component writes colours as {token} placeholders; render() fills them per theme. The website has one (light)
theme, so the -light and dark files share the same palette: the cards read as paper on GitHub's dark background too.
Nothing here uses scripts, external fonts or external images.
"""
import base64, colorsys, json
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / 'assets'
W = 840
SANS = "Jost,'Segoe UI',Helvetica,Arial,sans-serif"
DISPLAY = "Bricolage,Jost,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
    return '#%02X%02X%02X' % tuple(round(v * 255) for v in (r, g, b))


SITE = dict(                                   # values from the website's CSS custom properties
    bg=hsl(38, 62, 96),        # --cream
    surface='#FFFFFF',         # --paper
    elev=hsl(38, 48, 92),      # --cream-deep
    border=hsl(210, 11, 12),   # outlines are ink, like the site
    line='#D8D0C2',            # soft dividers
    grid='#F0E8DA',
    accent='#E3171B',          # --red, a touch deeper so small red text stays readable on cream
    accent2=hsl(0, 74, 45),    # --red-deep
    ink=hsl(210, 11, 12),      # --ink
    dim=hsl(210, 8, 32),       # --ink-soft
    muted='#6B6F74',
    onaccent='#FFFFFF',
    yellow=hsl(41, 99, 64), pink=hsl(342, 100, 88), peach=hsl(19, 97, 85), lavender=hsl(245, 100, 90),
    blue=hsl(221, 100, 79), cyan=hsl(177, 39, 72), green=hsl(76, 39, 72),
    # commit-clock periods: deeper versions of the lavender / yellow / peach / cyan pastels
    night='#6A5AE0', morning='#E8A100', afternoon='#F05A28', evening='#1E9A90',
)
THEMES = {'dark': dict(SITE), 'light': dict(SITE)}
PASTELS = ['pink', 'cyan', 'yellow', 'peach', 'green', 'lavender', 'blue']

_M = json.loads((ASSETS / 'metrics.json').read_text())
_F = {n: base64.b64encode((ASSETS / f'{n}.woff2').read_bytes()).decode() for n in ('bricolage-800', 'jost-400', 'jost-600')}
FONTS = (f"@font-face{{font-family:Bricolage;font-weight:800;src:url(data:font/woff2;base64,{_F['bricolage-800']}) format('woff2')}}"
         f"@font-face{{font-family:Jost;font-weight:400;src:url(data:font/woff2;base64,{_F['jost-400']}) format('woff2')}}"
         f"@font-face{{font-family:Jost;font-weight:600 700;src:url(data:font/woff2;base64,{_F['jost-600']}) format('woff2')}}")

# type scale (px at 840 wide; GitHub scales the whole image, so nothing below 11)
H1, H2, H3, BODY, SMALL, MICRO = 64, 24, 17, 14, 12.5, 11


def esc(s):
    return escape(str(s), quote=True)


def text(x, y, s, size=BODY, fill='ink', anchor='start', mono=False, weight=400, cls='', style='', ls=None):
    disp = not mono and weight >= 700 and size >= 15
    c = ' '.join(filter(None, ['m' if mono else '', 'd' if disp else '', cls]))
    if disp: weight = 800
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" fill="{{{fill}}}" text-anchor="{anchor}" font-weight="{weight}"'
            + (f' class="{c}"' if c else '') + (f' style="{style}"' if style else '')
            + (f' letter-spacing="{ls:g}"' if ls is not None else '') + f'>{esc(s)}</text>')


def tspans(x, y, parts, size=BODY, mono=True, weight=400):
    """one line made of (text, token) runs, e.g. syntax highlighting"""
    inner = ''.join(f'<tspan fill="{{{tok}}}">{esc(s)}</tspan>' for s, tok in parts)
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" font-weight="{weight}"{" class=\"m\"" if mono else ""} xml:space="preserve">{inner}</text>'


def rect(x, y, w, h, r=3, fill='surface', stroke='border', extra='', sw=2, shadow=0):
    sh = (f'<rect x="{x + shadow:g}" y="{y + shadow:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{{ink}}"/>' if shadow else '')
    s = f' stroke="{{{stroke}}}" stroke-width="{sw:g}"' if stroke else ''
    return sh + f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{{{fill}}}"{s}{extra}/>'


def width(s, size, mono=False, weight=400):
    """rendered width from the embedded fonts' real advance widths"""
    if mono:
        return len(s) * size * 0.602
    t = _M['bricolage-800'] if weight >= 700 and size >= 15 else _M['jost-600' if weight >= 600 else 'jost-400']
    return sum(t.get(ch, .55) for ch in s) * size


def chip(x, y, label, fill='surface', ink='ink', size=12.5, mono=True, pad=10, h=24, shadow=2):
    w = width(label, size, mono, 600 if not mono else 400) + pad * 2
    return (rect(x, y, w, h, 3, fill, 'border', sw=1.5, shadow=shadow)
            + text(x + pad, y + h / 2 + size * 0.36, label, size, ink, mono=mono, weight=400 if mono else 600)), w


def dots(x=26, y=27):
    """window chrome: three filled dots in the site's red / yellow / cyan"""
    return ''.join(f'<circle cx="{x + i * 18}" cy="{y}" r="5.5" fill="{{{c}}}" stroke="{{ink}}" stroke-width="1.5"/>'
                   for i, c in enumerate(('accent', 'yellow', 'cyan')))


def grid(w, h, top=0, step=40):
    g = ''.join(f'<path d="M{x} {top}V{h}"/>' for x in range(step, w, step))
    g += ''.join(f'<path d="M0 {y}H{w}"/>' for y in range(top + step, h, step))
    return f'<g stroke="{{grid}}" stroke-width="1">{g}</g>'


CSS_BASE = (FONTS + 'text{font-family:%s}.d{font-family:%s;letter-spacing:-.02em}.m{font-family:%s}'
            '@keyframes fade{from{opacity:0}to{opacity:1}}'
            '@keyframes rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}'
            '@keyframes blink{0%%,49%%{opacity:1}50%%,100%%{opacity:0}}'
            '@keyframes spin{to{transform:rotate(360deg)}}'
            '@keyframes draw{from{stroke-dashoffset:var(--l)}to{stroke-dashoffset:0}}'
            '@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}'
            '.fade{animation:fade .8s ease-out both}.rise{animation:rise .7s cubic-bezier(.2,.7,.2,1) both}'
            '.blink{animation:blink 1.1s steps(1) infinite}'
            '.grow{transform-box:fill-box;transform-origin:left;animation:grow .9s cubic-bezier(.2,.7,.2,1) both}'
            '.draw{animation:draw 1.8s cubic-bezier(.4,0,.2,1) both}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}') % (SANS, DISPLAY, MONO)


def delay(s):
    """animation-delay style. 'both' fill keeps the start state only while animating, so a renderer without
    CSS animation shows the finished, fully readable frame (the static fallback)."""
    return f'animation-delay:{s:.2f}s'


SH = 6     # hard shadow offset of full cards


def svg(w, h, title, desc, body, css='', card=True):
    frame = rect(1.5, 1.5, w - SH - 3, h - SH - 3, 4, 'bg', 'border', sw=2.5, shadow=SH) if card else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
            f'<style>{CSS_BASE}{css}</style>{frame}{body}</svg>')


def window(w, h, title, desc, prompt, right, body, css=''):
    """the standard card: paper title bar with dots and a prompt, cream body with the site's faint grid"""
    iw, ih = w - SH - 3, h - SH - 3
    top = (f'<clipPath id="c"><rect x="3" y="3" width="{iw - 3}" height="{ih - 3}" rx="3"/></clipPath>'
           f'<g clip-path="url(#c)">{grid(w, h, 52)}<rect x="0" y="0" width="{w}" height="52" fill="{{surface}}"/></g>'
           f'<path d="M2.75 52.5H{iw + .25}" stroke="{{ink}}" stroke-width="2"/>'
           + dots() + text(86, 32, prompt, 13, 'ink', mono=True) + text(w - SH - 22, 32, right, 12, 'muted', 'end', mono=True))
    return svg(w, h, title, desc, top + body, css)


def render(svg_text, theme):
    out = svg_text
    for k, v in THEMES[theme].items():
        out = out.replace('{' + k + '}', v)
    return out


def write(out_dir, name, svg_text):
    """writes name.svg and name-light.svg; returns True if either changed (keeps commits quiet)"""
    changed = False
    for theme, suffix in (('dark', ''), ('light', '-light')):
        p = out_dir / f'{name}{suffix}.svg'; s = render(svg_text, theme)
        if not p.exists() or p.read_text() != s:
            p.write_text(s); changed = True
    return changed


# --------------------------------------------------------------- icons (24x24 line icons, stroke = token)
def icon(name, x, y, s=24, col='ink', sw=1.9):
    k = s / 24
    g = f'<g transform="translate({x:g} {y:g}) scale({k:g})" fill="none" stroke="{{{col}}}" stroke-width="{sw / k:g}" stroke-linecap="round" stroke-linejoin="round">'
    P = {
        'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
        'linkedin': '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10.5V17M8 7.2v.1M12 17v-6.5M12 13c0-2 1.2-2.7 2.5-2.7S17 11 17 13v4"/>',
        'mail': '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="M4 7l8 6 8-6"/>',
        'youtube': '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.3v5.4l4.6-2.7z"/>',
        'dev': '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M7 9.5v5h1c1.2 0 1.8-.9 1.8-2.5S9.2 9.5 8 9.5zM14 9.5h-2v5h2M12 12h1.6M15.5 9.5l1.2 5 1.2-5"/>',
        'instagram': '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17 7v.1"/>',
        'x': '<path d="M4.5 4.5l15 15M19.5 4.5l-15 15"/>',
        'code': '<path d="M8.5 7.5L4 12l4.5 4.5M15.5 7.5L20 12l-4.5 4.5M13.5 5l-3 14"/>',
        'layers': '<path d="M12 3.5l8.5 4.5L12 12.5 3.5 8z"/><path d="M3.5 12l8.5 4.5 8.5-4.5M3.5 16l8.5 4.5 8.5-4.5"/>',
        'shield': '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.2-7.5 9.5-4.3-1.3-7.5-4.9-7.5-9.5V6z"/><path d="M9 12l2.2 2.2L15.5 10"/>',
        'pen': '<path d="M4 20l4.2-1 10.6-10.6a2.1 2.1 0 0 0-3-3L5.2 16z"/><path d="M14 7l3 3"/>',
        'terminal': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M7 9.5l3 2.5-3 2.5M12.5 15h4.5"/>',
        'window': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M3 9h18M6 6.8v.1M8.5 6.8v.1"/>',
        'grid': '<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>',
        'pin': '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
        'arrow': '<path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/>',
    }
    return g + P[name] + '</g>'
