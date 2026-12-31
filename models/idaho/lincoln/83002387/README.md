---
nrhp_ref: '83002387'
name: Ritter, William M., House
state: idaho
county: lincoln
city: Shoshone
address: NE of Shoshone
gers_id: 0800df04-59fc-425a-97c1-6d0515545426
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.3545443
lat: 43.01949486666666
eave_height_m: 3.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002387
sculpt: sculpt.py
anchor:
  lon: -114.3545443
  lat: 43.01949486666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b2497ec4af965cc05ad8d30e7f824540a6e0df56b0965cc054d3e4187f8245403584be4fb0965cc0a1e0bdfe7f8245408d391966b2965cc0e2cf4b2080824540e04e7d7bb2965cc0ef6fd05e7d8245409402c1d2af965cc0b48531337d824540b2497ec4af965cc05ad8d30e7f824540
  bbox:
  - -114.3546437
  - 43.0194458
  - -114.354478
  - 43.0195351
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002387 — Ritter, William M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Approx. 32-foot-square house, composition-shingled hipped roof, high centered red brick chimney, close eaves with exposed rafters, centered shed dormer on right exposure, one truncated corner forming corner entrance with triangular stoop and roof overporch, 12-foot walls, double-hung windows, shed-roofed frame rear addition (back porch/garage). Photo from southwest.

## Match decision

Point-in-footprint; 13.2x9.3m outline includes rear addition, so 9.7m-square main house is modelled at documented scale with addition demoted at the +u end; too-big.
Candidate 0800df04-59fc-425a-97c1-6d0515545426 v4, score 90.0, dist 0.0m, area 114.5m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-114.3545443, 43.01949486666666), never the NRHP point [-114.35455655299995, 43.019504116000064].

## Model / stages / palette / heights

1. Massing: documented-form block 9.7x9.7m in footprint frame (u at 177.5°), offset (-1.4,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.2, 0.18, 0.16, 1], roof [0.3, 0.27, 0.25, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture stone; eave 3.7m / total 6.3m from nomination stories/dimensions and photo proportion.

Gaps: Truncated corner approximated by corner door/stoop rather than cutting the wall plane; dormer side from photo. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3/3/2.5/2.5/2.5 = 2.7; Verdict: HELD; Largest discrepancy: Roof too shallow and shed dormer shrunk to a small box vs steep hip and large dormer in photo.; footprintProblem: too-big

Fix: Hip roof steepened TOTAL 6.3->7.4m with close eaves; shed dormer enlarged to 4.2m wide with paired sash; rear addition shrunk/demoted and darkened; stone wall lightened, roof/chimney red-brown for documented red brick chimney. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: Footprint includes rear addition (too-big); truncated corner still approximated. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Judge reviews

Scores: 3/3/2.5/2.5/2.5 = 2.7
Verdict: HELD
Largest discrepancy: Roof too shallow and shed dormer shrunk to a small box vs steep hip and large dormer in photo.
footprintProblem: too-big

Final scores: 3.5/3/3/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Footprint includes rear addition; truncated corner entrance still absent and shed dormer reads as a grey box on the steep hip.
footprintProblem: too-big
