---
nrhp_ref: '01001237'
name: Whitney, Cora B., School
state: vermont
county: Bennington
city: Bennington
address: 814 Gage St.
gers_id: 32f96e09-06ce-4805-8454-173584a3640d
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix partly
  lands vs photos 3/5: hipped entrance pavilion, paired wide front/side windows, marble stringcourses/basement
  band, rear-addition window banks, bow and enlarged twin chimneys now read. Remaining: windows render
  as hourglass/X black shapes not paired 1/1 with marble mullions, pavilion triplet/name panels and entrance
  ensemble are illegible at render scale, main hip roof is a flat dark slab, and 1957/1999 rear masses
  still dominate as large blank-roofed blocks.'
lon: -73.18271608888888
lat: 42.88175292222222
eave_height_m: 9.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001237
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix partly
    lands vs photos 3/5: hipped entrance pavilion, paired wide front/side windows, marble stringcourses/basement
    band, rear-addition window banks, bow and enlarged twin chimneys now read. Remaining: windows render
    as hourglass/X black shapes not paired 1/1 with marble mullions, pavilion triplet/name panels and
    entrance ensemble are illegible at render scale, main hip roof is a flat dark slab, and 1957/1999
    rear masses still dominate as large blank-roofed blocks.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: merged footprint includes rear wing and 1957/1999 additions; modelled as separate masses
  within it
sculpt: sculpt.py
anchor:
  lon: -73.18271608888888
  lat: 42.88175292222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000003c4aca82ae4b52c0356e2013df704540fa5a3c61ae4b52c0a3456c66e3704540f2cddb7db34b52c09797b2c2e370454033bd699fb34b52c0b74c3c56df704540e5ebd742b54b52c028c0666fdf7045403e1d3460b54b52c030197dbbdb7045406ed51aefb34b52c0bfa552a2db704540f78a1304b44b52c091894ad9d870454057827b54b24b52c0201620c0d870454057827b54b24b52c09d37047dd87045409a385e26af4b52c0bb50af4ad870454041070209af4b52c036d6b441dc7045404d817115b04b52c0a749df5adc7045407c050e0db04b52c0c42e4091dd70454040b91226b14b52c0652607a2dd704540703daf1db14b52c0a02413a6de704540f33570acb04b52c0d0a8af9dde7045400b783ea8b04b52c0765dae34df7045403c4aca82ae4b52c0356e2013df704540
  bbox:
  - -73.1829453
  - 42.8816007
  - -73.1825183
  - 42.8819507
publishable: false
---

# 01001237 — Whitney, Cora B., School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 bc3b04a303ca8dbc106dec14d6c8f3fe), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 2-story 5x2-bay Flemish-bond brick Colonial Revival school on raised marble basement, hipped overhanging roof, marble stringcourses (Sec.7).
- Centre 1-bay entrance pavilion with hipped roof, triplet upper windows, marble name panels; paired 1/1 windows each bay.
- 2-story 3x1 rear wing with bow window; twin ridge chimneys with hipped metal caps; 1957 and 1999 rear additions.

## Match decision

matched score 35.1, nearest 4.9m on Gage St. Footprint problem: merged footprint includes rear wing and 1957/1999 additions; modelled as separate masses within it.
Anchor = footprint ring vertex-mean (-73.18271608888888, 42.88175292222222), never the NRHP point.
Eave 9.2m, total 13.0m; Overture height 13.2.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: Front/side bays get single narrow windows instead of paired 1/1 with marble mullions and stringcourses, entrance pavilion is gable-roofed not hipped with triplet upper windows and name panels, raised marble basement is only a dark band, and the 1957/1999 rear additions are large blank masses with no window banks; rear bow window absent and twin capped chimneys are undersize.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Entrance pavilion roof corrected gable→hipped, with triplet upper windows, marble name panels and a proper door; front/side bays rebuilt as paired 1/1 windows (wide, mullioned) with marble stringcourses between floors and a raised marble basement band; rear 1957/1999 additions given regular two-row window banks instead of blank masses, rear bow window added as a curved bay, and the twin capped chimneys enlarged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 bc3b04a303ca8dbc106dec14d6c8f3fe). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
