# Developer OS: profile art

Every image in `art/` is drawn by `gen/build.py`. Each image has a dark file and a `-light` file.
`.github/workflows/profile-art.yml` redraws them every 6 hours and commits only files whose content changed.

| file | draws | data |
|---|---|---|
| `ds.py` | design system: theme tokens, type scale, window card, chips, icons, animation helpers | none |
| `art_static.py` | header, footer, about, link buttons, stack | text in the file |
| `art_projects.py` | NepLang flagship card, five project cards, "all repos" card | GitHub repo metadata |
| `analyze.py` | commit clock, language journey, WakaTime telemetry, contribution summary | GitHub API, WakaTime public stats |

Run locally: `GITHUB_TOKEN=$(gh auth token) python3 gen/build.py`

## Rules the art follows
- Colours are `{token}` placeholders resolved by `ds.render()`. Never hardcode a hex in a component; add a token to both themes in `ds.THEMES`.
- No scripts, external fonts or external images inside the SVGs. GitHub shows them as `<img>`.
- Animations use `fill-mode: both`, and reduced motion turns them off. If CSS animation never runs, the finished frame shows.
- Every number names its source on the card. The commit clock is GitHub activity, not coding hours. WakaTime is editor time. Missing data shows an "unavailable" state, never a guess.
- If one piece fails (for example the API is down), its previous file is kept and the rest still update.

## Common edits
- **Change profile text:** edit `NAME`, `TERMINAL`, `ABOUT` or `STACK` in `art_static.py`.
- **Add a project:** add a tuple to `PROJECTS` in `art_projects.py`, then add its `<a><picture>` line to README.md.
- **Add a social link:** add it to `LINKS` in `art_static.py` (and an icon to `ds.icon` if needed), then link it in README.md.
- **Language history from private repos:** add `{'Lang': ('YYYY-MM-DD', '#color')}` to `PRIVATE_FIRST_USE` in `analyze.py`. Use only real dates.
- **New panel:** write a function that returns `ds.window(...)`, then add it to `jobs` in `build.py`.
- **WakaTime:** the panel reads the public stats endpoint, so WakaTime must keep "coding activity" public. The plugin API key cannot read stats.
