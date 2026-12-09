#!/usr/bin/env python3
"""Developer OS profile art. Builds every SVG in art/ (dark + -light) from the design system in gen/ds.py.

  static   gen/art_static.py    header, footer, about, link buttons, stack       (content only, no API)
  projects gen/art_projects.py  NepLang + five project cards                       (GitHub repo metadata)
  data     gen/analyze.py       commit clock, language journey, WakaTime, activity (GitHub + WakaTime public stats)

Each piece is built on its own: if one fails (API down, rate limit) its previous file is kept and the rest still update.
Files are rewritten only when their content changes, so the workflow commits only real changes.
Run locally:  GITHUB_TOKEN=$(gh auth token) python3 gen/build.py
"""
import datetime as dt, json, os, sys, time, urllib.error, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ds, art_static as st, art_projects as pj, analyze as an

LOGIN = os.environ.get('PROFILE_LOGIN', 'charitraa')
OUT = Path(__file__).resolve().parent.parent / 'art'
NPT = dt.timezone(dt.timedelta(hours=5, minutes=45))


def api(url, data=None, tries=4):
    """GitHub API with retries for 5xx / secondary rate limits"""
    h = {'Authorization': 'bearer ' + os.environ['GITHUB_TOKEN'], 'User-Agent': 'profile-art', 'Accept': 'application/vnd.github+json'}
    for i in range(tries):
        req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 500, 502, 503) and i < tries - 1:
                wait = int(e.headers.get('Retry-After') or 0) or 5 * 2 ** i
                time.sleep(min(wait, 60)); continue
            raise
        except urllib.error.URLError:
            if i == tries - 1: raise
            time.sleep(5 * 2 ** i)


def fetch():
    now = dt.datetime.now(dt.timezone.utc)
    q = '''query($l:String!,$f:DateTime!,$t:DateTime!){user(login:$l){
    repositories(ownerAffiliations:OWNER,privacy:PUBLIC,first:100,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{name createdAt
    stargazerCount pushedAt primaryLanguage{name color} languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
    contributionsCollection(from:$f,to:$t){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'''
    v = {'l': LOGIN, 'f': (now - dt.timedelta(days=365)).isoformat(), 't': now.isoformat()}
    res = api('https://api.github.com/graphql', {'query': q, 'variables': v})
    if 'errors' in res:
        raise RuntimeError(res['errors'])
    u = res['data']['user']
    days = [(d['date'], d['contributionCount']) for w in u['contributionsCollection']['contributionCalendar']['weeks'] for d in w['contributionDays']]
    repos = u['repositories']['nodes']
    commit_times = []      # (repo, author date), up to 300 of my commits per public repo: feeds the commit clock
    for r in repos:
        for page in (1, 2, 3):
            try:
                cs = api(f'https://api.github.com/repos/{LOGIN}/{r["name"]}/commits?author={LOGIN}&per_page=100&page={page}')
            except Exception:
                break      # empty repo (409) or similar
            commit_times += [(r['name'], c['commit']['author']['date']) for c in cs]
            if len(cs) < 100:
                break
    return dict(repos=repos, days=days, commit_times=commit_times)


def stats(D):
    today = dt.datetime.now(NPT).date().isoformat()
    seq = [c for d, c in D['days'] if d <= today]
    best = cur = 0
    for c in seq:
        cur = cur + 1 if c else 0; best = max(best, cur)
    return dict(best=best, active_days=sum(1 for c in seq if c))


def main():
    OUT.mkdir(exist_ok=True)
    jobs = [('header', st.header), ('footer', st.footer), ('about', st.about), ('stack', st.stack)]
    jobs += [(f'link-{k}', (lambda k=k: st.link_button(k))) for k in st.LINKS]
    jobs += [('uptime', an.uptime)]
    try:
        D = fetch(); S = stats(D)
    except Exception as e:
        print('GitHub fetch FAILED, keeping previous data-driven art:', e); D = None
    if D:
        jobs += [('project-neplang', lambda: pj.neplang(D)), ('project-more', lambda: pj.more(D))]
        jobs += [(f'project-{p[0]}', (lambda p=p: pj.card(D, p))) for p in pj.PROJECTS]
        jobs += [('clock', lambda: an.clock(D)), ('journey', lambda: an.journey(D)), ('activity', lambda: an.activity(D, S))]
    failed = 0
    for name, fn in jobs:
        try:
            print(('updated ' if ds.write(OUT, name, fn()) else 'same    ') + name)
        except Exception as e:      # one broken piece must not stop the others; its old file stays
            failed += 1; print('FAILED  ', name, repr(e))
    return 1 if failed and not D else 0


if __name__ == '__main__':
    sys.exit(main())
