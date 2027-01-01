---
nrhp_ref: '84000019'
name: Litchfield Opera House
state: minnesota
county: meeker
city: Litchfield
address: 136 N. Marshall Ave.
gers_id: dbf58be6-6a14-4391-a334-681c303d5fab
overture_version: 2
status: finished
held_reason: null
lon: -94.5262867
lat: 45.1272917
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000019
sculpt: sculpt.py
anchor:
  lon: -94.5262867
  lat: 45.1272917
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f073d76daba157c091b17f434d904640fef4faeeb1a157c091b17f434d904640fef4faeeb1a157c0cfdbd8ec48904640f073d76daba157c0cfdbd8ec48904640f073d76daba157c091b17f434d904640
  bbox:
  - -94.5264852
  - 45.1272255
  - -94.5260882
  - 45.1273579
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000019 — Litchfield Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Renaissance Revival opera house/community building 52x107ft, soft yellow local clay brick running bond contrasting red brick/red terracotta patterns on two elevations; rusticated/striped lower wall, arched openings with circular/wreath terracotta ornaments, pedimented entrance bay dated 1900 with LITCHFIELD lettering, hipped roof with finials, raised rear stage block. Historic photo viewed.

## Match decision

Named candidate score61.9 dist3.1m area459m2, margin52.5; 31x15m outline converges with documented 107x52ft. Identity confident.
Chosen GERS `dbf58be6-6a14-4391-a334-681c303d5fab` v2, score 61.9, dist 3.1 m, area 459.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.5262867, 45.1272917), never the NRHP point [-94.52615299899998, 45.12719772600008].
Frame 14.64×31.18 m at -90.0°, front at +v, centre offset (0.0, 0.0).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 6.2 m / total 8.0 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.82, 0.72, 0.5, 1], roof [0.45, 0.46, 0.48, 1], accent [0.55, 0.3, 0.24, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84000019 Litchfield Opera House

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: solid red lower band overstates the rusticated/striped lower wall; side arched-window rhythm is more regular than photo evidence
footprintProblem: none

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Historic photo/text: one-story yellow-brick Renaissance Revival block 52x107 ft, red terracotta patterning, arched openings with circular ornaments, pedimented dated entrance, hipped roof with finials, raised rear stage. Model dimensions/footprint converge, hip roof, pediment, discs, central finial and stage block all present. Lower red band is too solid, side openings are evenly invented, and wreath/lettering detail is simplified to discs.

Regression/detail check: Openings stay regular without random complication; silhouette finial is a finial, not a spire. Roof hip is broad/low but consistent with photo; stage block placement should be checked against rear in fix round if any.
