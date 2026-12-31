---
nrhp_ref: '94000568'
name: St. Scholastica Rectory
state: south-dakota
county: Sanborn
city: Letcher
address: W side of Fourth St., between Wisconsin and State Sts.
gers_id: b729ba79-f12c-4278-b777-ce11d01c6230
status: held
held_reason: shared/merged footprint with church 94000567 - split inferred, not surveyed
footprint_problem: merged
lon: -98.13580624999999
lat: 43.896037183333334
eave_height_m: 6.4
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000568
sculpt: sculpt.py
anchor:
  lon: -98.13580624999999
  lat: 43.896037183333334
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': 'b729ba79-f12c-4278-b777-ce11d01c6230', 'version': 4, 'score': 25.1, 'distM': 14.9, 'areaM2': 396.7, 'height': 4.1034040451049805, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': ['dist 14.9m'], 'outline': [[-98.1359608, 43.8960291], [-98.1358145, 43.8960316], [-98.1358119, 43.8959514], [-98.1356404, 43.8959543], [-98.135646, 43.896131], [-98.1359639, 43.8961257], [-98.1359608, 43.8960291]], 'wkb_hex': '010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540', 'centroid': [-98.1357799, 43.8960531]})
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540
  bbox: [-98.1359639, 43.8959514, -98.1356404, 43.896131]
quality:
  verdict: HELD
  score: 3.30
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: shared/merged footprint with church 94000567 - split inferred, not surveyed
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
publishable: false
---

# 94000568 - St. Scholastica Rectory

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 5, sha256 7cbc290e61e5361fa2ce7703b60390ddd0ae17a06b9469d012a23857cfff06dd, hash-verified equal to `rounds/stage-5.gltf`). Rounds 1-3 and 5 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **held** (HELD, mean 3.30, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`94000568-Text.pdf`, `94000568-Photos.pdf`; extracted text read, photo pages rendered and viewed). 1906 American Foursquare rectory facing east: 2-story white clapboard, hipped roof with front (east) and south hipped dormers, wide boxed eaves, wraparound 1-story hipped porch (front + north side) with round columns/lattice skirting, polygonal bays south (1-story) and north (2-story), 1-over-1 sash, high concrete foundation, brick chimney. SHARED FOOTPRINT: same top candidate b729ba79 as church; L outline read as ML-merged church northern bar + rectory SE block (13.8x8.9m). Rectory modelled only in SE block; split inferred. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': 'b729ba79-f12c-4278-b777-ce11d01c6230', 'version': 4, 'score': 25.1, 'distM': 14.9, 'areaM2': 396.7, 'height': 4.1034040451049805, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': ['dist 14.9m'], 'outline': [[-98.1359608, 43.8960291], [-98.1358145, 43.8960316], [-98.1358119, 43.8959514], [-98.1356404, 43.8959543], [-98.135646, 43.896131], [-98.1359639, 43.8961257], [-98.1359608, 43.8960291]], 'wkb_hex': '010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540', 'centroid': [-98.1357799, 43.8960531]} `b729ba79-f12c-4278-b777-ce11d01c6230` v4, area 397 m2, distance 14.9 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `merged`.

## Stages

1 Massing: foursquare block + south bay in SE block, hip roof, wraparound porch decks/roofs. 2 Openings: front door/large window, 1-over-1 sash, porch columns, east+south dormers, chimney. 3 Materials: foundation, lattice skirting, belt/frieze, steps, rear stair shed.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 6.4 m, total 8.9 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 3.0, openings/bays 3.5, features 3.0, materials 3.5, footprint fit 2.5; mean 3.10; verdict **HELD** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Shared/merged footprint split inferred (same GERS b729ba79-f12c-4278-b777-ce11d01c6230 as church 94000567, rectory in SE block); elongated block reads less Foursquare-cube, porch roof flat/shed-like vs 1-story hipped wraparound, dormers gabled vs hipped. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Porch roofs hipped front and north wrap (raised hip, not flat/shed); front and south dormers rebuilt hipped with bands of three windows; porch railing added front (split at steps) and north wrap, lattice skirting lightened with uprights; south one-story polygonal bay given angled windows and the north two-story polygonal bay built at the porch termination with tripartite windows both stories and door to porch; main block narrowed toward a Foursquare cube, north porch shortened to terminate at the bay. Shared/merged split remains inferred. Regression/detail: az -45/45 checked, round columns/steps/chimney retained, window rhythm regular.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `7cbc290e61e5361fa2ce7703b60390ddd0ae17a06b9469d012a23857cfff06dd` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.30, HELD); stage-3 mean was 3.10. No index edits in this round.
