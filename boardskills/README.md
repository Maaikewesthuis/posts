# Boardskills

Public media for @getboardskills (Instagram) and, after launch, Pinterest. Make reads the raw URLs from here.

## Layout

- `_assets/fonts` – Archivo (variable width), the house typeface
- `_assets/brand` – wordmarks and logo marks (black and white)
- `_assets/photos` – reusable photos; new post photos go in the week folder instead
- `_tools/render.py` – renders carousels from a JSON spec (`python3 render.py spec.json out/`)
- `_tools/example-spec.json` – the approved example posts, the reference for the format
- `<YYYY-Www>/<post-name>/` – one folder per post: slides `<post-name>-<n>.jpg`, photos, and `item.json`

## Spec format

`{"posts":[{"name":"…","pillar":"Skills|Drills|Thrills|Gear & trips","slides":[…]}]}`

Slide types: `cover` (photo, title, sub) · `step` (num, title, body, diagram: hands | front-foot | stance | inline `<svg>`, tip) · `photo` (photo, big, small) · `table` (title, rows, bar, tip) · `end` (title, text, cta).

## Rules

Every post follows the Boardskills Fundament (Visual identity, Tone of voice) and passes the 10/10 check in the marketing and content strategy before it goes into the Make queue. Images always show the board sport the post is about, and no image is used twice.

Raw URL pattern: `https://raw.githubusercontent.com/Maaikewesthuis/posts/main/boardskills/<path>`
