# aihousesdesign.com

Rebuilt site for the new repo — deploy this tree on Vercel (the site owner
deploys it himself after review). Nothing here has been pushed to the old
repo (`1njam0mvt/aihousedesign.com`); that repo is untouched.

## Base

- Source: the site zip supplied by the owner, 2026-12-24 (308 files).
- Base commit on the old repo: `44821ffa` ("Integrate setup guide updates
  and complete Studio workflows", 2026-12-16).
- This rebuild changes only the five sections below. Sitemap, robots, SEO
  playbook and existing images are unchanged, except where a section
  genuinely needed a corrected image (backyard hero, home-addition hero).

## What was rebuilt (2026-12-24)

Five sections, matched one by one against home-design.ai (crawled
2026-12-24) and merged into the site's existing Features pages at the same
URLs, under the same header menu, in the site's own theme (white `#fff`,
ink `#1A1A1A`, green `#235d42` / `#2D8A5E`). No dummy or placeholder
content; no credit pricing (the site is free, no login, no signup);
Generate wires to the site's existing Pollinations photo workflow and says
so honestly when it is unavailable.

- **Interior Design** — 12 workbench pages: `/features/interior-design`
  (Design/Edit tabs, 12 room types, 8 styles, example modal), room design,
  kitchen, bathroom, bedroom, decor, window, flooring, ceiling, wall,
  declutter/room cleaner (slider reversed, furnished → empty), and a new
  `/features/tools/cabinet-design` (4 cabinet types, 8 styles, door style,
  6 colours, 6-card idea grid). Sliders use the site's own true same-room
  interior pair; the cabinet slider is one kitchen photo with a labelled
  finish-preview tint (no true cabinet pair exists).
- **Exterior & Landscape** — rebuilt in place at their old 404 URLs:
  `/features/tools/exterior-renovator` (true exterior pair slider),
  `/features/landscaping`, `/features/tools/garden-design`, plus backyard
  (new real backyard hero photo — the old hero was the same timber house
  as home-addition) and home-addition (new construction hero). Menu labels
  now point at these rebuilt pages.
- **3D & Visualizations** — new `/features/3d-model-generator` (Text /
  Image / Sketch to 3D, links to the working `/ai-3d-model-generator`
  studio tool), floor plan to 3D, room planner, virtual staging (true
  interior pair slider; the furnishing video below it is a valid 8 s
  WebM — the earlier "0:00/buffering" was `preload="none"`, not a broken
  file), 3D video walkthrough (six-stage Courtyard House film, valid
  18 s MP4), and `/features/image-to-video` — its panel drives the
  site's existing room-animation editor (7 transitions, drone motions,
  day/night timelapse, 4/6/8 s, 720p/1080p, Play/Record). One tour covers
  one room; playing the room tours in order is the whole-house tour.
- **All Tools** — `/ai-studio` (71 tools) verified: every card links to a
  real live page. 36 competitor extra tools placed, none dropped: 14 on
  existing pages, 16 as 301 aliases to real equivalents, 6 as new plain
  guide pages (fence, pool, driveway, lighting plan, home organization,
  dining room), 1 alias + a related link on the Real Estate Agents
  solution page. No new solution role invented.
- **Floor Plans** — new `/features/floor-plan-creator`; the menu link
  "AI floor plan generator" now points at the real working studio tool
  (`/floor-plan-generator`); floor plan editor, sketch to floor plan,
  image to CAD (studio link `/image-to-dxf`), AI House Design flagship.
  Four free-to-use dimensioned plan images (Wikimedia Commons, see
  below) added as example images on the creator/generator pages.

Dead links fixed: the December 24 crawl found 17 dead Features entries +
Real Estate solution (18 × 404). After this rebuild the URL audit finds
**0 × 404** across 243 URLs; the dead URLs are either real pages now or
301 aliases to the right live page. Footer: 84 links audited, 0 dead.
Homepage: the "Design every room inside" cards now link to the six room
tool pages, and a new "Design the outside too" strip links roof, fence,
pool, driveway, garden and backyard. Homeowner stories stays empty on
purpose — no testimonials exist, and none were invented.

## Files changed (vs base 44821ffa)

Modified (6):

- `house-design-hub/app.py` — workbench context for `section_page`
  (hero/title override, photo mode + prompt substitution from the panel
  pickers, `comparison=None` on workbench pages, `kind="video"` for the
  tour page so the editor's mode/day-night controls render, FAQ ld from
  the workbench FAQ).
- `house-design-hub/core/site_sections.py` — merge hook at end of file:
  defensive imports of the six `workbench_*.py` modules, merges
  `WORKBENCH` / `PAGE_ADDITIONS` / `ALIASES_ADD` / `COMPARISON_ADD` /
  `MENU_FIXES`, adds `FEATURE_ROWS` rows (so new pages appear in
  `/ai-studio`) and new paths to `PUBLIC_PATHS` (aliases stay out of the
  sitemap), applies `SOLUTIONS_ADD` related links.
- `house-design-hub/core/real_photos.py` — room cards link to their tool
  pages (`tool` key added; designer prompts kept in the data).
- `house-design-hub/static/js/studio-images.js` — one-line fix: the
  submit button is now `button[type="submit"]`, so a panel with other
  buttons (room-type modal trigger) still disables the right one.
- `house-design-hub/templates/index.html` — room cards link to tool
  pages; new "Design the outside too" section (6 cards).
- `house-design-hub/templates/site_section.html` — workbench block:
  tool panel (tabs, option pickers, upload, mode select, prompt textarea,
  Generate form wired to the photo workflow, worked-example reveal),
  before/after slider, Capabilities (3), Why Choose (6), How It Works
  (3 steps), Explore cards, workbench FAQ (6), Try Now CTA band; header
  button and FAQ ld follow the workbench.

New (9 + 16 images):

- `house-design-hub/core/workbench_interior.py` — Section 1 (12 pages).
- `house-design-hub/core/workbench_exterior.py` — Section 2 (5 pages).
- `house-design-hub/core/workbench_3d.py` — Section 3 (5 pages).
- `house-design-hub/core/workbench_floorplans.py` — Section 5 (6 pages).
- `house-design-hub/core/workbench_extras.py` — competitor extras
  (6 new guide pages, 16 aliases, `EXTRAS_MAP`, `HOMEPAGE_NOTES`).
- `house-design-hub/core/workbench_tour.py` — `/features/image-to-video`
  panel driving the existing animation editor.
- `house-design-hub/static/css/tools-v1.css` — workbench styles, scoped
  under `.tool-page` (green/white/black only).
- `house-design-hub/static/js/tools-v1.js` — option pickers, tabs,
  before/after drag slider (eased), modals, tour-canvas helpers, prompt
  composition from pickers, control sync to the animation editor.
- `house-design-hub/static/img/tools/` (16 images) — 10 Pexels photos
  from the Dec 23 demo build (sources in
  `~/workspace/ai-house-design/video-sections-build/demo-repo/README.md`):
  cabinet walk-in closet, modern-house golden hour, empty/furnished
  living rooms, hardwood room, kitchen, bathroom, bedroom, wide
  panoramic; 2 Pexels photos (backyard wooden deck, Curtis Adams;
  garden patio seating, Đan Thy Nguyễn Mai); 4 Wikimedia Commons
  dimensioned plans (2 BHK bungalow, CC BY-SA 4.0 Jithurad4539;
  3-bedroom coloured, CC BY-SA 4.0 S2dgent; 35×30 CAD plan, CC0
  Er. Ayush Tomar; duplex 1,395 sq ft, CC BY-SA 4.0 SmartVilla —
  authors credited in the example alt text on the page).

## Verification (2026-12-24, Flask test client, no live browser)

- URL audit (243 URLs: menu destinations, all PAGES/HUBS/ALIASES, all
  `/ai-studio` cards, flagships, the crawl's 404 list): **0 × 404**,
  0 errors; the rest are 200 or intended 301s.
- All 29 workbench pages + 6 new guide pages render 200 with the tool
  panel; every explore-card href, page action, related link and studio
  link resolves 200/301; every referenced image exists on disk;
  `node --check` passes on both JS files.
- No lorem / TODO / placeholder content (the only "placeholder" string in
  rendered pages is the header search box's HTML `placeholder`
  attribute, which predates this rebuild). No prices, testimonials,
  reviews or stats invented; the only stat used is the published
  catalogue count (7,968 designs).
- Videos verified with ffprobe: `interior-furnishing-example.webm`
  (VP9, 960×540, 8 s) and `courtyard-construction.mp4` (H.264,
  1120×630, 18 s) are both valid.
- **Not verified here (needs a live browser):** dragging the sliders and
  playing/recording a tour in a real browser, and console errors on
  render. The parent agent should do a live-browser pass before the
  owner deploys.

## Rollback

To revert: check out base commit `44821ffa` from the old repo
(`1njam0mvt/aihousedesign.com`, main) — this rebuild touches only the
files listed above, so restoring those six modified files and deleting
the nine new files + `static/img/tools/` returns the tree to base.

