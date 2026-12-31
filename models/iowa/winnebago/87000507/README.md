---
nrhp_ref: '87000507'
name: Round Barn, Norway Township
state: iowa
county: Winnebago
city: Scarville
address: Off CR R60
gers_id: 414c6a94-2828-406b-8241-45aef97f04f5
status: held
held_reason: "severe footprint mismatch + extancy unverified; rematch/verify before publish"
footprint_problem: "CHECKED SEVERE extancy/footprint gate (stage-5 re-judge, unchanged): neither near ML rectangle (105.6/118.5m2) is round/barn-sized; modelled 16.4m-diameter true-round barn centred on 414c6a94 anchor exceeds ML outline; extancy unverified, possible demolition/ML split. Coordinator rematch/verify extancy with current imagery before publish."
lon: -93.59788200
lat: 43.48942500
eave_height_m: 7.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000507
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 1.5}
  footprint_problem: "CHECKED SEVERE extancy/footprint gate (stage-5 re-judge, unchanged): neither near ML rectangle (105.6/118.5m2) is round/barn-sized; modelled 16.4m-diameter true-round barn centred on 414c6a94 anchor exceeds ML outline; extancy unverified, possible demolition/ML split. Coordinator rematch/verify extancy with current imagery before publish."
  held_reason: "severe footprint mismatch + extancy unverified; rematch/verify before publish"
  review_status: "independent RE-judge stage 5 (did not sculpt), 2026-12-31; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.59788200
  lat: 43.48942500
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000060eae74d456657c08dee2076a6be454060eae74d456657c0b8e9cf7ea4be45409d84d217426657c0b8e9cf7ea4be45409d84d217426657c08dee2076a6be454060eae74d456657c08dee2076a6be4540
  bbox: [-93.59798, 43.489395, -93.597784, 43.489455]
publishable: false
---

# 87000507 - Round Barn, Norway Township

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final script = stage 5).
Rounds `rounds/stage-1.gltf` massing, `stage-2.gltf` openings/features,
`stage-3.gltf` materials/refinement, `stage-5.gltf` judge fix (candidate). `render.png` via `pipeline/render_gltf_png.py`.
Nomination Text/Photos cache-first from hidden_files/iowa-2026-12-31/nps-cache/;
Mapillary not used. Index/county README untouched (coordinator's). Status: **held** (independent judge 2026-12-31, mean 2.90, HELD; see JUDGE.md).

## Evidence
Sec.7/inventory: true-round Johnston Bros clay-tile barn, small tile below/larger above, central silo, 8-section conical asphalt roof, large hay dormer half-conical over hay doors; 80-ft-diameter boundary circle. Photo: tile cylinder, conical roof, hay dormer, small windows/doors.

## Match decision
Nearest candidate 414c6a94 (6.5 m) used only as anchor. **footprintProblem SEVERE: both near candidates are ML rectangles (105.6/118.5 m2), neither round nor barn-sized; modelled 16.4 m-diameter true-round form centred on anchor exceeds ML outline. Extancy unverified — possible demolition/ML split; coordinator rematch/verify before publish.**

## Stages
1. Massing/footprint lock. 2. Openings/identity features. 3. Materials/refinement (candidate).

## Gaps
Diameter estimated (boundary 80 ft incl. margin); dormer azimuth from photo only; extancy unknown.

## Independent judge (2026-12-31, did not sculpt)
Mean 2.90 — massing 3.5, openings 3.0, features 3.5, materials 3.0, footprint 1.5; verdict HELD. footprint_problem checked: CHECKED SEVERE: neither near ML rectangle (105.6/118.5m2) is round/barn-sized; modelled 16.4m-diameter true-round barn centred on anchor exceeds ML outline; extancy unverified, possible demolition/ML split. Coordinator rematch/verify extancy before publish. Largest discrepancy: Footprint/extancy: obtain current imagery/rematch proving barn extant and its true outline/centre; do not ship on ML-rectangle anchor. Full review in JUDGE.md.

## Stage 5 fix (2026-12-31) — status: held, re-judged stage 5
Shallower true 8-section conical roof (apex 12.5→11.25 m, total height 13.4→12.6 m), enlarged projecting hay dormer with half-conical cap and tangent ground hay doors, explicit small-tile (lower) / larger-tile (upper) course banding. Severe footprint/extancy gate unchanged — rematch/verify extancy still required before publish.
Candidate rebuilt from clean final `sculpt.py` (stage 5), copied to `rounds/stage-5.gltf`, `render.png` regenerated. Quality scores above are the stage-3 independent judge's, unchanged; identity/footprint gates remain HELD after stage-5 re-judge (see below).

## Independent RE-judge, stage 5 (2026-12-31, did not sculpt)
Mean 2.90 — massing 3.5, openings 3.0, features 3.5, materials 3.0, footprint 1.5; verdict **HELD** (pass bar mean >=3.5, no category <3, footprint >=3, identity gates pass). Gate: CHECKED SEVERE extancy/footprint gate (stage-5 re-judge, unchanged): neither near ML rectangle (105.6/118.5m2) is round/barn-sized; modelled 16.4m-diameter true-round barn centred on 414c6a94 anchor exceeds ML outline; extancy unverified, possible demolition/ML split. Coordinator rematch/verify extancy with current imagery before publish. Largest discrepancy: Footprint/extancy: obtain current imagery/rematch proving barn extant and its true outline/centre; do not ship on ML-rectangle anchor. Geometrically, remodel dormer as dark half-conical projection and thin the openings. Full review appended in JUDGE.md. No sculpt edits by re-judge; candidate = rounds/stage-5.gltf (md5-verified).
