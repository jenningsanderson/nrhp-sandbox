---
nrhp_ref: 83001140
name: First Free Will Baptist Church and Vestry
state: new-hampshire
county: grafton
city: Ashland
address: 13--15 N. Main St.
gers_id: 2e302621-5ac7-4598-ad1d-14fe0cdef975
overture_version: 2
status: finished
held_reason: null
lon: -71.632711175
lat: 43.694922524999996
eave_height_m: 6.2
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001140
sculpt: sculpt.py
anchor:
  lon: -71.632711175
  lat: 43.694922524999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000784da3247fe851c01a379089efd84540c76c24647be851c0d3b8dc05efd84540d303d5f57ae851c09b65602ef3d84540135a208b7ee851c01296c2cdf3d845409cb3f4577ee851c099ddee40f8d845404d6c996780e851c0d4f59f90f8d84540b25f1c0181e851c00d0dd5def1d84540e348b1ed7ee851c0c0b74489f1d84540784da3247fe851c01a379089efd84540
  bbox:
  - -71.6328738
  - 43.6947944
  - -71.6325049
  - 43.6950856
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001140 — First Free Will Baptist Church and Vestry

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

L complex: brick church parallel to N Main three bays wide four long, eastern gable facade two entries flanking central louvered window, tall semicircular stained windows four per long side, three-stage wooden tower eastern roof (shingled base, louvred belfry, clock stage, two-stage concave roof finial), brick vestry perpendicular near street and wooden new vestry joining. Photo 1 viewed.

## Match decision

Chosen 2e302621 v2 score38.1 dist1.9m area506.7 class church. Rejected neighbouring houses/commercial 17-30m.
Identity: confident: score38.1 dist1.9m church-class L complex 507m2.
Anchor = footprint ring vertex-mean (-71.632711175, 43.694922524999996), never the NRHP point [-71.63268917299996, 43.69505590500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 10.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.

Heights eave 6.2 m / total 17.8 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 83001140 First Free Will Baptist Church and Vestry
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Vestry window rhythm is invented arched bays; verify against nomination before adding detail.
footprintProblem: none
Brick church, eastern gable facade, three-stage tower and perpendicular vestry form the L complex.
Two entries flanking central louvered/stained window and four tall side windows are correct.
Tower clock disc, staged roofs and finial match silhouette; concave roof stages simplified.
Church-class footprint at 1.9m is confident; complex is substantially modelled.
