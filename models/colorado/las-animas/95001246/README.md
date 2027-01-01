---
nrhp_ref: 95001246
name: First Christian Church
state: colorado
county: las-animas
city: Trinidad
address: 200 S. Walnut St.
gers_id: 24b33534-d454-45a3-95d8-1d6305fa4682
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.501511
lat: 37.1690753
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001246
sculpt: sculpt.py
anchor:
  lon: -104.501511
  lat: 37.1690753
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000E24E33EE17205AC03EBB325EA9954240C8E64FC01B205AC0B168DF81A6954240E77BFC9419205AC07954A1269F95424001E4DFC215205AC006A7F402A2954240E24E33EE17205AC03EBB325EA9954240
  bbox:
  - -104.5016938
  - 37.1689194
  - -104.5013282
  - 37.1692312
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001246 — First Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: two-story full basement red brick common bond church sloping site, concrete water table, gabled roof, arched windows, entry porch/tower element, doors basement level.

## Match decision

score56 dist10m name First Christian Church margin18; 630m2.
Chosen GERS `24b33534-d454-45a3-95d8-1d6305fa4682` v2, score 55.5, dist 9.5 m,
area 630 m², margin 17.5, sources OpenStreetMap, Microsoft ML Buildings, Overture height 5.954883575439453, name 'First Christian Church', evidence ['dist 9.5m', "name-sim 1.00 'First Christian Church'"].
Anchor = footprint ring vertex-mean (-104.501511, 37.1690753), never the NRHP point [-104.50122375499996, 37.16898776700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.6×22.8 m block (u at -64.7°, front +v), gable_u roof, 2 stories.
2. Openings/features: 6 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.4 m / total 10.2 m — Overture 5.95m below eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 95001246 First Christian Church (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: entry porch/tower element token at corner; sloping-site full basement and arched window hierarchy weak in gable block
footprintProblem: none
