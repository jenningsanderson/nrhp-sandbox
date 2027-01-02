---
nrhp_ref: '94000567'
name: St. Scholastica Catholic Church
state: south-dakota
county: Sanborn
city: Letcher
address: W side of Fourth St., between Wisconsin and State Sts.
gers_id: b729ba79-f12c-4278-b777-ce11d01c6230
status: held
held_reason: shared/merged footprint with rectory 94000568 - split inferred, not surveyed
footprint_problem: merged
lon: -98.13580624999999
lat: 43.896037183333334
eave_height_m: 4.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000567
sculpt: sculpt.py
anchor:
  lon: -98.13580624999999
  lat: 43.896037183333334
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': 'b729ba79-f12c-4278-b777-ce11d01c6230', 'version': 4, 'score': 23.8, 'distM': 16.2, 'areaM2': 396.7, 'height': 4.1034040451049805, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': ['dist 16.2m'], 'outline': [[-98.1359608, 43.8960291], [-98.1358145, 43.8960316], [-98.1358119, 43.8959514], [-98.1356404, 43.8959543], [-98.135646, 43.896131], [-98.1359639, 43.8961257], [-98.1359608, 43.8960291]], 'wkb_hex': '010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540', 'centroid': [-98.1357799, 43.8960531]})
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540
  bbox: [-98.1359639, 43.8959514, -98.1356404, 43.896131]
quality:
  verdict: HELD
  score: 3.50
  footprint_fit: 2.5
  massing_roof: 4.0
  openings_bays: 4.0
  features: 3.5
  materials: 3.5
  held_reason: shared/merged footprint with rectory 94000568 - split inferred, not surveyed
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
publishable: false
---

# 94000567 - St. Scholastica Catholic Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 5, sha256 179c904eb5e2ac1472f52db1a0fc99d5a94096aaacb6de58593b89d6f07d0383, hash-verified equal to `rounds/stage-5.gltf`). Rounds 1-3 and 5 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **held** (HELD, mean 3.50, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`94000567-Text.pdf`, `94000567-Photos.pdf`; extracted text read, photo pages rendered and viewed). 1900 Late Gothic Revival cruciform white clapboard church facing east on Fourth St: central square entry tower rising above ridge, broached hexagonal spire with triangular dormers, gothic-arch stained-glass tower/transept windows, 3 nave windows per side, lower transept and apse gables, sacristy north rear, high concrete foundation, brick apse chimney. SHARED FOOTPRINT: top candidate b729ba79 is also rectory top candidate; outline is L-shaped (northern bar 25.5x10.7m + south-east block 13.8x8.9m) read as ML-merged church (north bar, E-W nave) + rectory (SE block). Church modelled only in northern bar; split inferred, not surveyed. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': 'b729ba79-f12c-4278-b777-ce11d01c6230', 'version': 4, 'score': 23.8, 'distM': 16.2, 'areaM2': 396.7, 'height': 4.1034040451049805, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': ['dist 16.2m'], 'outline': [[-98.1359608, 43.8960291], [-98.1358145, 43.8960316], [-98.1358119, 43.8959514], [-98.1356404, 43.8959543], [-98.135646, 43.896131], [-98.1359639, 43.8961257], [-98.1359608, 43.8960291]], 'wkb_hex': '010300000001000000070000006f62ed94b38858c0d561e014b1f24540a5f44c2fb18858c05e17d929b1f24540163a6524b18858c018e71489aef245400c811255ae8858c0f49a68a1aef2454053758f6cae8858c044f7ac6bb4f24540f1fbeda1b38858c0744d373fb4f245406f62ed94b38858c0d561e014b1f24540', 'centroid': [-98.1357799, 43.8960531]} `b729ba79-f12c-4278-b777-ce11d01c6230` v4, area 397 m2, distance 16.2 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `merged`.

## Stages

1 Massing: nave/transept/apse/tower prisms in northern bar, gable roofs, broach + hexagonal spire. 2 Openings: gothic nave/transept/tower/belfry windows, east door, apse pair, chimney. 3 Materials: foundation, tower belt cornices, steps, basement lean-to, spire dormers/cross.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 4.2 m, total 16.0 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 3.5, openings/bays 3.5, features 3.0, materials 3.0, footprint fit 2.5; mean 3.10; verdict **HELD** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Shared/merged footprint split is inferred, not surveyed: same GERS b729ba79-f12c-4278-b777-ce11d01c6230 as rectory 94000568, church confined to northern bar of L outline; cruciform transept projection reads weak in render and walls render grey vs white clapboard. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Transept projection strengthened (wider/deeper, roof raised) with large tripartite transept windows (centre + side lights, both ends) and the three nave windows forward of the transept; clapboard whitened toward white; spire refined as broached hexagonal drum + hexagonal pyramid with triangular-capped dormers, cross finial retained; sacristy moved to the north rear clear of the transept. Shared/merged footprint split remains inferred, not surveyed — no footprint-fit claim raised. Regression/detail: az -45/45 checked, gothic openings regular, cross not spire/statue confusion.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `179c904eb5e2ac1472f52db1a0fc99d5a94096aaacb6de58593b89d6f07d0383` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.50, HELD); stage-3 mean was 3.10. No index edits in this round.
