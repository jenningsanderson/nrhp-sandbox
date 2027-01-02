---
nrhp_ref: '10000952'
name: Wewela Hall
state: south-dakota
county: Tripp
city: Wewela
address: Lots 3 and 4, Block 34, Government Townsite of Wewela
gers_id: 78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2
status: held
held_reason: candidate identity/orientation unverified - rotated vs nomination compass
footprint_problem: wrong-shape
lon: -99.78435015
lat: 43.0143975
eave_height_m: 3.7
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000952
sculpt: sculpt.py
anchor:
  lon: -99.78435015
  lat: 43.0143975
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate #{'gers': '78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2', 'version': 4, 'score': 9.3, 'distM': 30.7, 'areaM2': 131.3, 'height': 3.413705587387085, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': [], 'outline': [[-99.7844442, 43.0143603], [-99.7842593, 43.0143563], [-99.7842561, 43.0144347], [-99.784441, 43.0144387], [-99.7844442, 43.0143603]], 'wkb_hex': '010300000001000000050000005c22725534f258c02d6eed8ed68145405e45eb4d31f258c0ec7e5f6dd6814540104c7f4031f258c0bb360affd88145400f29064834f258c0fc259820d98145405c22725534f258c02d6eed8ed6814540', 'centroid': [-99.7843502, 43.0143975]})
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000005c22725534f258c02d6eed8ed68145405e45eb4d31f258c0ec7e5f6dd6814540104c7f4031f258c0bb360affd88145400f29064834f258c0fc259820d98145405c22725534f258c02d6eed8ed6814540
  bbox: [-99.7844442, 43.0143563, -99.7842561, 43.0144387]
quality:
  verdict: HELD
  score: 3.20
  footprint_fit: 2.0
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: candidate identity/orientation unverified - rotated vs nomination compass
  note: ship everything, quality noted; iterate up to 10 while improving
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
publishable: false
---

# 10000952 - Wewela Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = stage 5, sha256 8fee938f76898f63b277849535e40d77a418cff5a95b62f153c7c0c4b281b5f8, hash-verified equal to `rounds/stage-5.gltf`). Rounds 1-3 and 5 saved in `rounds/`. Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary imagery used (nomination evidence sufficient; no attribution owed). Status: **held** (HELD, mean 3.20, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared South Dakota NPS cache (`10000952-Text.pdf`, `10000952-Photos.pdf`; extracted text read, photo pages rendered and viewed). 1926 one-story tin-clad false-front hall: semi-circular-centred parapet, centred gabled entry addition, arch roof (steel over tin), stamped tin siding, 6/6 windows flanking entry, 3 windows one long side, shed kitchen + basement-access additions on other long side, stage at rear. Photos PDF is 1.9KB placeholder; exterior photos embedded in Text PDF viewed. MATCH: top candidate 27348aed (66m2 square) rejected; candidate #1 78cfa32b (15.3x9.1m, 131m2) matches hall dimensions in photos/sketch but long axis E-W vs nomination north facade/N-S axis - modelled to footprint with false front west, additions south, compass discrepancy flagged. Held. No Mapillary used.

## Match decision / footprint evidence

Chosen candidate #{'gers': '78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2', 'version': 4, 'score': 9.3, 'distM': 30.7, 'areaM2': 131.3, 'height': 3.413705587387085, 'floors': None, 'name': None, 'sources': ['Microsoft ML Buildings'], 'evidence': [], 'outline': [[-99.7844442, 43.0143603], [-99.7842593, 43.0143563], [-99.7842561, 43.0144347], [-99.784441, 43.0144387], [-99.7844442, 43.0143603]], 'wkb_hex': '010300000001000000050000005c22725534f258c02d6eed8ed68145405e45eb4d31f258c0ec7e5f6dd6814540104c7f4031f258c0bb360affd88145400f29064834f258c0fc259820d98145405c22725534f258c02d6eed8ed6814540', 'centroid': [-99.7843502, 43.0143975]} `78cfa32b-e4dd-46e5-a286-e7b6bf6aa8c2` v4, area 131 m2, distance 30.7 m from NRHP point, Overture release 2026-12-16.0. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point; anchor unverified. footprintProblem: `wrong-shape`.

## Stages

1 Massing: hall block, entry addition, stepped arch roof, kitchen/basement shed additions. 2 Openings: flanking 6/6, entry windows/door, long-side windows incl. tin-covered fourth, rear/kitchen doors+windows. 3 Materials: stepped false-front parapet, tin seams, foundation, steps.

## Palette / heights

Heights photo-estimated from nomination photos (no reliable Overture height used): eave 3.7 m, total 5.6 m. Colours from nomination materials/photos as recorded in `sculpt.py`.

## Gaps / unmodelled

Interior out of scope. Exact dimensions, window counts where photos are obscured, and any footprint split/identity inference noted above are unverified; judge should weigh the match evidence and footprintProblem. Iteration continues after judging (up to 10 rounds while improving).

## Judge reviews

Independent judge fdd7e071-00f7-48af-84b5-2bcd44a896ca 2026-12-31 (did not sculpt), stage 3: massing/roof 3.0, openings/bays 3.5, features 2.5, materials 3.5, footprint fit 2.0; mean 2.90; verdict **HELD** (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: False-front parapet stepped vs Section 7/photos semi-circular centre + horizontal ends, and arch roof rendered as stepped terraces vs smooth arch; footprint long axis E-W rotated vs nomination north facade/N-S axis, candidate #1 identity unverified. Full review, regression/detail pass and fixes in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

Stepped parapet replaced by a smooth extruded false-front profile (semi-circular centre, horizontal ends) and stepped arch terraces by a smooth arch roof with end caps and slight eave overhangs; entry addition given paired four-pane windows on the facade, door on the compass-mapped east side and blank opposite side per Section 7; additions kept on the model-south (nomination east) elevation with kitchen (SE) and centred basement access, their doors on the nomination-north faces; nomination-west elevation corrected to three windows plus the tin-covered fourth at the southwest-corner end. Orientation/identity remains unverified; stamped GEO MULLIN lettering still not modelled (noted). Regression/detail: az -45/45/180 checked, tin seams/flanking 6/6 retained.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `8fee938f76898f63b277849535e40d77a418cff5a95b62f153c7c0c4b281b5f8` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.20, HELD); stage-3 mean was 2.90. No index edits in this round.
