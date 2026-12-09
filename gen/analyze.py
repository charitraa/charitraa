"""Data-driven Developer OS panels: coding clock, language journey, WakaTime telemetry, contribution summary.

Sources (nothing invented; every panel names its source on the card):
  clock     author timestamps of my commits on default branches of public repos, Asia/Kathmandu.
            GitHub activity, not hours spent coding and not a productivity measure.
  journey   GitHub linguist bytes per public repo. "First recorded" = creation date of the first public repo where
            the language is >= 5% of the code (a recorded appearance, not a learning date). "Share" = average fraction
            per repo. PRIVATE_FIRST_USE holds languages whose history is only in private repos (real dates).
  uptime    WakaTime public stats (last 7 days) + the WakaTime all-time badge. No project names are shown.
  activity  GitHub contribution calendar (last 12 months).
"""
import datetime as dt, json, math, re, urllib.request
from ds import SH, W, text, tspans, rect, chip, width, icon, window, delay, esc

NPT = dt.timezone(dt.timedelta(hours=5, minutes=45))
AUTOMATED = {'Python_Script', 'charitraa'}           # timer-driven commits / profile edits, not coding activity
IGNORE_LANGS = {'Rich Text Format'}
PRIVATE_FIRST_USE = {'PHP': ('2024-06-23', '#4F5D95')}   # pcpscollege (private), later the Marwadi sites
WAKA_USER = '8b338e0c-5f4d-4b55-9596-6a45dec526a1'
PERIODS = [('Night', 0, 6), ('Morning', 6, 12), ('Afternoon', 12, 18), ('Evening', 18, 24)]
PERIOD_OF = lambda k: PERIODS[k // 6][0].lower()      # colour token for an hour


def foot(h, lines):
    return ''.join(text(40, h - 22 - 16 * (len(lines) - 1 - i), l, 11, 'muted', mono=True) for i, l in enumerate(lines))


# ------------------------------------------------------------------------------------------ clock
def h12(k):
    return f'{(k % 12) or 12} {"AM" if k % 24 < 12 else "PM"}'


def span12(k):
    a, b = h12(k), h12(k + 1)
    return f'{a.split()[0]}–{b}' if a.split()[1] == b.split()[1] else f'{a} – {b}'


def clock(D):
    hours, repos, first, last = [0] * 24, set(), None, None
    for repo, when in D['commit_times']:
        if repo in AUTOMATED:
            continue
        ts = dt.datetime.fromisoformat(when.replace('Z', '+00:00')).astimezone(NPT)
        hours[ts.hour] += 1; repos.add(repo)
        first = min(first, ts) if first else ts; last = max(last, ts) if last else ts
    total = sum(hours); h = 536
    cx, cy, r0, r1 = 228, 280, 58, 140
    mx = max(1, max(hours)); peak = max(range(24), key=lambda k: hours[k])
    css = (f'@keyframes bar{{from{{transform:scale(.2);opacity:0}}to{{transform:scale(1);opacity:1}}}}'
           f'.b{{transform-origin:{cx}px {cy}px;animation:bar .9s cubic-bezier(.2,.8,.2,1) both}}'
           f'.scan{{transform-origin:{cx}px {cy}px;animation:spin 30s linear infinite}}')
    pt = lambda k, r: (cx + r * math.cos(k / 24 * 2 * math.pi - math.pi / 2), cy + r * math.sin(k / 24 * 2 * math.pi - math.pi / 2))
    b = ''
    for r, d in ((r0, 'none'), ((r0 + r1) / 2, '2 5'), (r1, 'none')):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r:g}" fill="none" stroke="{{line}}" stroke-dasharray="{d}"/>'
    for k in range(24):
        (x0, y0), (x1, y1) = pt(k, r1 + 4), pt(k, r1 + (10 if k % 6 == 0 else 6))
        b += f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{{muted}}"/>'
    for k, anc, dx in ((0, 'middle', 0), (6, 'start', -6), (12, 'middle', 0), (18, 'end', 6)):
        x, y = pt(k, r1 + 21); b += text(round(x + dx, 1), round(y + 4, 1), h12(k), 11, 'dim', anc, mono=True)
    R = r1 + 38
    for name, a0, a1 in PERIODS:
        (xa, ya), (xb, yb), (xm, ym) = pt(a0 + .2, R), pt(a1 - .2, R), pt((a0 + a1) / 2, R)
        b += f'<path d="M{xa:.1f} {ya:.1f}A{R} {R} 0 0 1 {xb:.1f} {yb:.1f}" fill="none" stroke="{{line}}" stroke-width="1.5"/>'
        w = width(name.upper(), 10, True) + 18
        b += rect(round(xm - w / 2, 1), round(ym - 10, 1), round(w, 1), 20, 3, {'Night': 'lavender', 'Morning': 'yellow', 'Afternoon': 'peach', 'Evening': 'cyan'}[name], 'border', sw=1.5) + text(round(xm, 1), round(ym + 3.6, 1), name.upper(), 10, 'ink', 'middle', mono=True, weight=600)
    for k in range(24):
        if not hours[k]:
            continue
        (x0, y0), (x1, y1) = pt(k + .5, r0 + 6), pt(k + .5, r0 + 8 + (r1 - r0 - 12) * hours[k] / mx)
        op = 1 if k == peak else .4 + .6 * hours[k] / mx
        b += (f'<path class="b" style="{delay(k * .035)}" d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}" stroke="{{{PERIOD_OF(k)}}}" '
              f'stroke-opacity="{op:.2f}" stroke-width="{10 if k == peak else 8}" stroke-linecap="round"/>')
    xs, ys = pt(peak + .5, r1)
    b += f'<g class="scan"><path d="M{cx} {cy}L{xs:.1f} {ys:.1f}" stroke="{{accent}}" stroke-opacity=".5"/><circle cx="{xs:.1f}" cy="{ys:.1f}" r="3" fill="{{accent}}"/></g>'
    b += f'<circle cx="{cx}" cy="{cy}" r="{r0 - 6}" fill="{{surface}}" stroke="{{ink}}" stroke-width="2"/>'
    b += text(cx, cy + 5, f'{total:,}', 26, 'ink', 'middle', mono=True, weight=700) + text(cx, cy + 24, 'COMMITS', 9.5, 'dim', 'middle', mono=True, weight=600, ls=.6)
    # right column
    X = 470
    b += text(X, 100, 'Commit clock', 28, 'ink', weight=800) + text(X, 124, 'When my commits are made, by hour of day.', 14, 'dim')
    per = [(n, sum(hours[a:c])) for n, a, c in PERIODS]
    best = max(per, key=lambda p: p[1])[0]
    stats = [('MOST ACTIVE HOUR', span12(peak), f'{hours[peak]} commits'),
             ('MOST ACTIVE PERIOD', best, f'{max(c for _, c in per) / max(1, total):.0%} of commits'),
             ('RECORDED', f'{total:,} commits', f'{len(repos)} repos')]
    y = 150
    for i, (k, v, s) in enumerate(stats):
        g = rect(X, y, 326, 50, 3, ('yellow', 'peach', 'surface')[i], 'border', sw=2, shadow=3) + text(X + 16, y + 19, k, 10, 'ink', weight=600, ls=1.1)
        g += text(X + 16, y + 39, v, 15.5, 'ink', mono=True, weight=700) + text(X + 310, y + 39, s, 11.5, 'ink', 'end', mono=True)
        b += f'<g class="rise" style="{delay(.2 + i * .1)}">{g}</g>'; y += 60
    y += 10
    for n, c in per:
        f = c / max(1, total)
        b += text(X, y + 4, n, 12.5, 'ink') + rect(X + 100, y - 4, 180, 8, 1, 'surface', 'border', sw=1.2)
        b += f'<rect class="grow" x="{X + 100}" y="{y - 4}" width="{max(3, 180 * f):.1f}" height="8" rx="1" fill="{{{n.lower()}}}" stroke="{{ink}}" stroke-width="1.2"/>'
        b += text(X + 330, y + 4, f'{f:.0%}', 12, 'ink', 'end', mono=True, weight=700); y += 22
    period = f'{first:%b %Y} – {last:%b %Y}' if first else 'no data'
    b += foot(h, [f'Source: GitHub commit timestamps, public repos, {period}. Timer-driven repos excluded.',
                  'GitHub commit activity. Not hours spent coding, not a measure of productivity.'])
    desc = (f'Commit clock, Asia/Kathmandu: {total} commits from {period}. Most active hour {span12(peak)}, most active period {best}. '
            + ', '.join(f'{n} {c}' for n, c in per) + '.')
    return window(W, h, 'Commit clock', desc, '~ $ analyze --me --clock', 'Asia/Kathmandu · UTC+05:45', b, css)


# ------------------------------------------------------------------------------------------ journey
def journey_data(D):
    first, share, recent, nrec = {}, {}, {}, 0
    cutoff = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=365)).isoformat()
    repos = [r for r in D['repos'] if (r.get('languages') or {}).get('edges')]
    for r in repos:
        edges = [e for e in r['languages']['edges'] if e['node']['name'] not in IGNORE_LANGS]
        total = sum(e['size'] for e in edges) or 1; rec = r['pushedAt'] >= cutoff; nrec += rec
        for e in edges:
            n, f = e['node']['name'], e['size'] / total
            share[n] = share.get(n, 0) + f
            if rec: recent[n] = recent.get(n, 0) + f
            if f >= .05 and (n not in first or r['createdAt'] < first[n][0]):
                first[n] = (r['createdAt'][:10], e['node']['color'] or '#8B949E', r['name'])
    private = set()
    for n, (when, col) in PRIVATE_FIRST_USE.items():
        if n not in first or when < first[n][0]:
            first[n] = (when, col, None); private.add(n)
    nr = max(1, len(repos))
    keep = sorted(first, key=lambda n: -share.get(n, 0))[:12]
    for n in private:
        if n not in keep: keep = keep[:11] + [n]
    rows = sorted(((n, first[n][0], first[n][1], share.get(n, 0) / nr, n in private) for n in keep), key=lambda x: x[1])
    now = sorted(recent.items(), key=lambda x: -x[1])[:4]
    return rows, [(n, v / max(1, nrec)) for n, v in now], len(D['repos']), len(first)


def journey(D):
    rows, now, nrepo, nlang = journey_data(D)
    n = len(rows); top, step = 152, 28
    h = top + (n - 1) * step + 96
    X0, LX = 40, 140
    b = text(X0, 100, 'Language journey', 28, 'ink', weight=800)
    b += text(X0, 122, 'First recorded appearance of each language, and its average share per repo.', 14, 'dim')
    L = (n - 1) * step
    b += f'<path class="draw" style="--l:{L}" d="M{LX} {top}V{top + L}" stroke="{{ink}}" stroke-width="2" stroke-dasharray="{L}" stroke-dashoffset="0"/>'
    mxs = max([r[3] for r in rows if not r[4]] or [1]); year = None
    for i, (name, when, col, share, priv) in enumerate(rows):
        y = top + i * step; g = ''
        if when[:4] != year:
            year = when[:4]; g += text(X0, y + 4.5, year, 13, 'ink', mono=True, weight=700)
        g += text(X0 + 46, y + 4.5, dt.date.fromisoformat(when).strftime('%b'), 11.5, 'dim', mono=True)
        g += f'<circle cx="{LX}" cy="{y}" r="6.5" fill="{col}" stroke="{{ink}}" stroke-width="2"/>'
        g += text(LX + 20, y + 5, name, 14.5, 'ink', weight=600)
        bx = LX + 150
        g += rect(bx, y - 4, 170, 8, 1, 'surface', 'border', sw=1.2)
        if priv:
            g += text(bx + 180, y + 4.5, 'private', 11.5, 'muted', mono=True)
        else:
            g += f'<rect class="grow" style="{delay(.3 + i * .1)}" x="{bx}" y="{y - 4}" width="{max(3, 170 * share / mxs):.1f}" height="8" rx="1" fill="{col}" stroke="{{ink}}" stroke-width="1.2"/>'
            g += text(bx + 180, y + 4.5, f'{share * 100:.1f}%' if share >= .001 else '<0.1%', 11.5, 'ink', mono=True, weight=600)
        b += f'<g class="rise" style="{delay(.15 + i * .1)}">{g}</g>'
    X = 580; pw = 214
    ph = 40 + len(now) * 46
    b += rect(X, top - 26, pw, ph, 3, 'surface', 'border', sw=2, shadow=4) + text(X + 16, top - 2, 'NOW · LAST 12 MONTHS', 10, 'accent', weight=600, ls=1)
    cols = {r[0]: r[2] for r in rows}
    for i, (nm, f) in enumerate(now):
        y = top + 26 + i * 46
        g = text(X + 16, y, nm, 14.5, 'ink', weight=600) + text(X + pw - 16, y, f'{f:.0%}', 13, 'ink', 'end', mono=True, weight=700)
        g += rect(X + 16, y + 9, pw - 32, 6, 1, 'surface', 'border', sw=1.2)
        g += f'<rect class="grow" x="{X + 16}" y="{y + 9}" width="{max(3, (pw - 32) * f):.1f}" height="6" rx="1" fill="{cols.get(nm, "{accent}")}" stroke="{{ink}}" stroke-width="1.2"/>'
        b += f'<g class="rise" style="{delay(.5 + i * .12)}">{g}</g>'
    yy = top - 26 + ph + 14
    if rows:
        dom = max((r for r in rows if not r[4]), key=lambda r: r[3])
        g = rect(X, yy, pw, 62, 3, 'yellow', 'border', sw=2, shadow=4) + text(X + 16, yy + 24, 'MOST USED · ALL PUBLIC REPOS', 10, 'ink', weight=600, ls=1)
        g += text(X + 16, yy + 47, dom[0], 15, 'ink', weight=700) + text(X + pw - 16, yy + 47, f'{dom[3]:.0%}', 13, 'ink', 'end', mono=True, weight=700)
        b += f'<g class="rise" style="{delay(.9)}">{g}</g>'
    lines = ['First recorded = first public repo with >=5% of its code in that language (not a learning date).',
             'Share = average fraction of each public repo, GitHub linguist bytes.']
    if any(r[4] for r in rows):
        lines[1] += ' ' + ', '.join(r[0] for r in rows if r[4]) + ': private repos, share not measured.'
    b += foot(h, lines)
    desc = 'Language journey by first recorded appearance: ' + '; '.join(
        f'{r[0]} {r[1][:7]}' + (', private repos' if r[4] else f', {r[3]:.1%} average share') for r in rows) + '.'
    return window(W, h, 'Language journey', desc, '~ $ analyze --me --languages', f'{nlang} languages · {nrepo} public repos', b)


# ------------------------------------------------------------------------------------------ WakaTime
def wakatime():
    """public stats only (API keys can no longer read stats); returns None when unavailable"""
    def get(url):
        req = urllib.request.Request(url, headers={'User-Agent': 'profile-art'})
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.read().decode()
    try:
        s = json.loads(get(f'https://wakatime.com/api/v1/users/{WAKA_USER}/stats/last_7_days'))['data']
        if s.get('status') != 'ok' or not s.get('total_seconds_including_other_language'):
            return None
    except Exception:
        return None
    try:
        badge = get(f'https://wakatime.com/badge/user/{WAKA_USER}.svg')
        alltime = next((t for t in re.findall(r'>([^<]*hrs?[^<]*)<', badge)), None)
    except Exception:
        alltime = None
    return s, alltime


def hm(sec):
    m = int(round(sec / 60)); return f'{m // 60}h {m % 60:02d}m'


def uptime():
    data = wakatime(); h = 470
    if not data:
        b = text(40, 110, 'WakaTime data unavailable', 22, 'ink', weight=700)
        b += text(40, 138, 'The public WakaTime stats endpoint did not answer during this build. The panel will refresh on the next run.', 13, 'dim')
        return window(W, 200, 'Coding telemetry unavailable', 'WakaTime data was unavailable at build time.', '~ $ uptime --coding', 'WakaTime · unavailable', b)
    s, alltime = data
    today = dt.datetime.now(NPT).date(); end = today - dt.timedelta(days=0 if s.get('is_including_today') else 1); start = end - dt.timedelta(days=6)
    tot = s['total_seconds_including_other_language']; avg = s.get('daily_average_including_other_language') or tot / 7
    b = text(40, 100, 'Coding telemetry', 28, 'ink', weight=800)
    b += text(40, 122, 'Editor time recorded by WakaTime. Project names are private and not shown.', 14, 'dim')
    tiles = [('ALL TIME', alltime.replace(' hrs', 'h').replace(' mins', 'm') if alltime else 'n/a', 'since Aug 2023'),
             ('LAST 7 DAYS', hm(tot), f'{start:%d %b} – {end:%d %b}'), ('DAILY AVERAGE', hm(avg), f'{s.get("days_minus_holidays", 7)} active days')]
    x = 40
    for i, (k, v, sub) in enumerate(tiles):
        g = rect(x, 142, 240, 86, 3, ('yellow', 'pink', 'cyan')[i], 'border', sw=2, shadow=4) + text(x + 16, 165, k, 10, 'ink', weight=600, ls=1.1)
        g += text(x + 16, 194, v, 22, 'ink', mono=True, weight=700) + text(x + 16, 214, sub, 11, 'ink', mono=True)
        b += f'<g class="rise" style="{delay(i * .1)}">{g}</g>'; x += 256

    def bars(x, y, title, items, n=4, w=220):
        g = text(x, y, title, 10, 'accent', weight=600, ls=1.1); y += 22
        for it in items[:n]:
            g += text(x, y, it['name'], 12.5, 'ink') + text(x + w, y, f'{it["percent"]:.0f}%', 12, 'ink', 'end', mono=True, weight=700)
            g += rect(x, y + 7, w, 6, 1, 'surface', 'border', sw=1.2)
            g += f'<rect class="grow" x="{x}" y="{y + 7}" width="{max(3, w * it["percent"] / 100):.1f}" height="6" rx="1" fill="{{accent}}" stroke="{{ink}}" stroke-width="1.2"/>'
            y += 32
        return g
    langs = [l for l in s.get('languages', []) if l['percent'] >= 1]
    b += bars(40, 266, 'LANGUAGES', langs, 4)
    b += bars(310, 266, 'EDITORS', s.get('editors', []), 3)
    b += bars(576, 266, 'ACTIVITY TYPE', s.get('categories', []), 2, 210)
    b += text(576, 266 + 22 + 2 * 32 + 8, f'OS: {", ".join(o["name"] for o in s.get("operating_systems", [])[:2])}', 11.5, 'dim', mono=True)
    b += foot(h, [f'Source: WakaTime public stats, {start:%d %b} – {end:%d %b %Y} (Asia/Kathmandu); all-time from the WakaTime badge.',
                  '"AI Coding" is WakaTime\'s own category for AI-assisted editor sessions.'])
    desc = (f'WakaTime, {start} to {end}: {hm(tot)} recorded, daily average {hm(avg)}, all time {alltime}. Languages: '
            + ', '.join(f'{l["name"]} {l["percent"]:.0f}%' for l in langs[:4]) + '. Editors: '
            + ', '.join(f'{e["name"]} {e["percent"]:.0f}%' for e in s.get('editors', [])[:3]) + '. Activity: '
            + ', '.join(f'{c["name"]} {c["percent"]:.0f}%' for c in s.get('categories', [])) + '.')
    return window(W, h, 'Coding telemetry', desc, '~ $ uptime --coding', f'WakaTime · updated {today:%d %b %Y}', b)


# ------------------------------------------------------------------------------------------ contributions
def activity(D, S):
    days = D['days'][-365:]; tot = sum(c for _, c in days); best = max(days, key=lambda x: x[1]) if days else ('', 0)
    tiles = [('CONTRIBUTIONS', f'{tot:,}', 'last 12 months'), ('ACTIVE DAYS', f'{S["active_days"]}', f'of {len(days)}'),
             ('LONGEST STREAK', f'{S["best"]} days', 'last 12 months'), ('BUSIEST DAY', f'{best[1]}', dt.date.fromisoformat(best[0]).strftime('%d %b %Y') if best[0] else '')]
    h = 126; b = ''; x = 2
    for i, (k, v, sub) in enumerate(tiles):
        g = rect(x, 20, 186, 86, 3, ('pink', 'yellow', 'cyan', 'lavender')[i], 'border', sw=2.5, shadow=SH) + text(x + 16, 44, k, 10, 'ink', weight=600, ls=1.1)
        g += text(x + 16, 75, v, 21, 'ink', mono=True, weight=700) + text(x + 16, 95, sub, 11, 'ink', mono=True)
        b += f'<g class="rise" style="{delay(i * .08)}">{g}</g>'; x += 210
    from ds import svg
    return svg(W, h, 'Contribution summary', f'GitHub contributions, last 12 months: {tot} contributions, {S["active_days"]} active days, '
               f'longest streak {S["best"]} days, busiest day {best[0]} with {best[1]}.', b, card=False)
