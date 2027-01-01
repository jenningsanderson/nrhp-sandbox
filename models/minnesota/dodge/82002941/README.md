---
nrhp_ref: '82002941'
name: Eureka Hotel
state: minnesota
county: dodge
city: Kasson
address: 101 3rd Ave. SW
gers_id: eb299fec-2b7a-468a-b300-0b24e7250bd9
overture_version: 2
status: finished
held_reason: null
lon: -92.75221243
lat: 44.0283513
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002941
sculpt: sculpt.py
anchor:
  lon: -92.75221243
  lat: 44.0283513
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e873a4e9223057c047d80121a303464058207a52263057c05915e126a3034640e0be6955263057c061ca1bbb9f034640c4c83780233057c0e44c13b69f034640fa68cc7f233057c031d0b52fa0034640a7b228ec223057c09c10df2ea0034640e873a4e9223057c047d80121a3034640
  bbox:
  - -92.7523397
  - 44.0283115
  - -92.7521309
  - 44.0284165
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002941 — Eureka Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1894 two-story rectangular orange-brick hotel approx 45x35 ft, cross-gable roof, east-west axis, north side originally primary facade fronting rail line, ornamental fretwork in north gable, east-end main entrance sheltered by small wood-frame porch, small one-story stuccoed addition on southwest corner; photos show segmental-arch windows both floors, white stucco addition, gabled dormer/cross gable.

## Match decision

Chosen GERS `eb299fec-2b7a-468a-b300-0b24e7250bd9` v2, score 34.5, dist 5.5 m,
area 188.9 m², margin 7.4 over next candidate, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 5.5m']. Anchor = footprint ring vertex-mean
(-92.75221243, 44.02835130), never the NRHP point (-92.75236738499996, 44.02826668100005).
Identity confidence / flags: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 6.4 m / total 9.2 m from nomination form and photo
proportion. Palette wall [0.62, 0.35, 0.22, 1], roof [0.4, 0.38, 0.36, 1], accent/trim [0.85, 0.8, 0.68, 1],
texture brick. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 82002941

Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: model footprint/block (~16.7x11.6m, 188.9m2) is larger than documented approx 45x35ft hotel
footprintProblem: too-big

Section 7/photos: 1894 two-story orange-brick rectangular hotel approx 45x35ft, cross-gable roof, east-west axis, north primary facade, fretwork in north gable, east entrance with small wood porch, one-story stucco SW addition, segmental-arch 2-over-2 sash. Model captures cross gables, arched regular windows both floors, east porch, white stucco addition and brick palette; fretwork/gable casements weak and stucco addition reads hollow in render. Match score 34.5/dist 5.5m but margin only 7.4 and area exceeds documented plan, hence footprint 3/too-big. Regression/detail: window regularity good, chimney present, no invented signage, cross-gable silhouette correct.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
