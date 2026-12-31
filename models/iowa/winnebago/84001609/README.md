---
nrhp_ref: '84001609'
name: Forest City Public Library
state: iowa
county: Winnebago
city: Forest City
address: 137 S. Clark St. (E. I St. and Clark)
gers_id: eac0e01c-5129-4cb0-b3ca-5eec98e6ecde
status: held
held_reason: "delisted (removed 2016) and razed gate + mean below bar; successor footprint, coordinator decide demolished-record handling"
footprint_problem: "CHECKED delisted+RAZED gate (stage-5 re-judge): SHPO 2015-10-29 letter in cached Text PDF states the property was razed; 2016-01-12 SHPO delisting request and NPS REMOVED sheet follow. The modelled eac0e01c footprint named 'Forest City Municipal Library' is therefore a successor/site footprint, not the extant historic building (prior 'delisted-but-extant' reading corrected); west front assumed, Photos PDF not digitized. Do not publish as listed/extant NRHP; coordinator to decide demolished-record handling."
lon: -93.63767545
lat: 43.26566793
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001609
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: "CHECKED delisted+RAZED gate (stage-5 re-judge): SHPO 2015-10-29 letter in cached Text PDF states the property was razed; 2016-01-12 SHPO delisting request and NPS REMOVED sheet follow. The modelled eac0e01c footprint named 'Forest City Municipal Library' is therefore a successor/site footprint, not the extant historic building (prior 'delisted-but-extant' reading corrected); west front assumed, Photos PDF not digitized. Do not publish as listed/extant NRHP; coordinator to decide demolished-record handling."
  held_reason: "delisted (removed 2016) and razed gate + mean below bar; successor footprint, coordinator decide demolished-record handling"
  review_status: "independent RE-judge stage 5 (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.63767545
  lat: 43.26566793
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000006eaded4d16857c09323f83a04a245408395f9fdd16857c0d710c1ddfea1454020b18284cd6857c042f5c594fea14540a305685bcd6857c093c7d3f203a2454006eaded4d16857c09323f83a04a24540
  bbox: [-93.6378169, 43.2655817, -93.637534, 43.2657541]
publishable: false
---

# 84001609 - Forest City Public Library

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final script = stage 5).
Rounds `rounds/stage-1.gltf` massing, `stage-2.gltf` openings/features,
`stage-3.gltf` materials/refinement, `stage-5.gltf` judge fix (candidate). `render.png` via `pipeline/render_gltf_png.py`.
Nomination Text/Photos cache-first from hidden_files/iowa-2026-12-31/nps-cache/;
Mapillary not used. Index/county README untouched (coordinator's). Status: **held** (independent judge 2026-12-31, mean 3.20, HELD; see JUDGE.md).

## Evidence
Inventory/Sec.7: 1899, brick/stone trim, Richardsonian commercial, overlapping bays, round-arch + square-headed openings in triangular configurations; center parapet lowered, inscription removed, center ground window partly bricked. Photos not digitized.

## Match decision
Top candidate accepted: named Forest City Municipal Library, 5.4 m. **footprintProblem: 22.9x18.1 m skewed quad; west front to Clark St assumed from 137 S. Clark address, unverified (no photo); census STATUS=Removed/delisted — coordinator to confirm shipping a delisted-but-extant building; Overture height 4.59 m too low for modelled 2-story 7.6 m eave.**

## Stages
1. Massing/footprint lock. 2. Openings/identity features. 3. Materials/refinement (candidate).

## Gaps
No photo viewed (not digitized); bay rhythm/heights estimated; front orientation assumed west.

## Independent judge (2026-12-31, did not sculpt)
Mean 3.20 — massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint 3.0; verdict HELD. footprint_problem checked: CHECKED delisted gate: Text PDF front matter is 2016 REMOVAL/delisting (SHPO 2016-01-12, REMOVED from National Register); named extant library footprint 22.9x18.1m skew quad, west front assumed, no photo. Coordinator must confirm shipping delisted-but-extant; do not publish as listed NRHP. Largest discrepancy: Delisted status is gating, not geometry: verify coordinator intent before any publish; geometrically west parapet/pilaster front is assumed without photo and roof reads generic low hip. Full review in JUDGE.md.

## Stage 5 fix (2026-12-31) — status: held, re-judged stage 5
Triangular west-front bay grouping (tall center arch, lower flanking arches, small square lights between), projecting pilasters with stone capitals/bases, stone entrance surround/lintel with wider steps, corbelled cornice, stone parapet caps, and low hip set behind parapets on all sides (replacing street-visible slab/generic hip). Delisted (removed 2016) identity gate unchanged — coordinator confirmation still required; west front still assumed, no photo.
Candidate rebuilt from clean final `sculpt.py` (stage 5), copied to `rounds/stage-5.gltf`, `render.png` regenerated. Quality scores above are the stage-3 independent judge's, unchanged; identity/footprint gates remain HELD after stage-5 re-judge (see below).

## Independent RE-judge, stage 5 (2026-12-31, did not sculpt)
Mean 3.10 — massing 3.0, openings 3.0, features 3.5, materials 3.5, footprint 2.0; verdict **HELD** (pass bar mean >=3.5, no category <3, footprint >=3, identity gates pass). Gate: CHECKED delisted+RAZED gate (stage-5 re-judge): SHPO 2015-10-29 letter in cached Text PDF states the property was razed; 2016-01-12 SHPO delisting request and NPS REMOVED sheet follow. The modelled eac0e01c footprint named 'Forest City Municipal Library' is therefore a successor/site footprint, not the extant historic building (prior 'delisted-but-extant' reading corrected); west front assumed, Photos PDF not digitized. Do not publish as listed/extant NRHP; coordinator to decide demolished-record handling. Largest discrepancy: Identity, not geometry: razed + delisted, modelled on successor library footprint. Coordinator must decide demolished-record handling before any publish; geometrically, un-bisect centre arch and evidence the front orientation/bays if retained as a demolished-record model. Full review appended in JUDGE.md. No sculpt edits by re-judge; candidate = rounds/stage-5.gltf (md5-verified).
