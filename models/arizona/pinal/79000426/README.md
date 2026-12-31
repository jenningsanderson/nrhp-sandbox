---
nrhp_ref: '79000426'
name: American Flag Post Office Ranch
state: arizona
county: pinal
city: Oracle
address: 5 mi. SE of Oracle
gers_id: 2aa452cd-1c53-4d65-92d6-f93328fbadf5
overture_version: 2
status: held
held_reason: 'identity_held: assumptive nearest'
lon: -110.7205271
lat: 32.58006095
eave_height_m: 3.1
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000426
sculpt: sculpt.py
anchor:
  lon: -110.7205271
  lat: 32.58006095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000215dc7131cae5bc0d2b139bd414a40408b1e53d21eae5bc03f6e64c33f4a4040bbd39d271eae5bc0f93da0223d4a4040511212691bae5bc08c81751c3f4a4040215dc7131cae5bc0d2b139bd414a4040
  bbox:
  - -110.7206312
  - 32.5799907
  - -110.720423
  - 32.5801312
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: assumptive nearest'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000426 — American Flag Post Office Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

One-storey adobe ranch/post-office house, original ~30x30ft four rooms plastered/painted white, overall ~30x52ft with rear/west addition and front/east screen porch, gable roof asphalt shingles sloping east-west, shed roofs over addition and porch, fireplace north wall, early 4/4 casement and 6/6 double-hung windows.

## Match decision

Chosen GERS `2aa452cd-1c53-4d65-92d6-f93328fbadf5` v2, score 31.7, dist 8.3 m,
area 164.7 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 8.3m score 31.7, no close rival; 165m2 fits documented overall plan; assumptive identity_held.
Anchor = footprint ring vertex-mean (-110.72052710, 32.58006095), never the NRHP point
(-110.72065711999994, 32.58014357400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.05, 0.95) of footprint extents
   (-8.56, 8.56, -4.83, 4.83) m, u at -157.0°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

Palette WALL [0.94, 0.92, 0.87, 1] texture `stucco` (documented material), ROOF [0.34, 0.3, 0.27, 1],
ACCENT [0.35, 0.28, 0.2, 1]. Heights eave 3.1 m / total 5.0 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 79000426 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3.5/3/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: front screen porch is modelled as open posts without screening, and fireplace chimney is a prominent central stack
footprintProblem: none

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
White plastered adobe core, gable asphalt roof, shed-roof rear addition and front porch, central door flanked by windows fit documented ~30x52 ft overall plan and 165 m2 footprint. Side/rear openings are generic rhythm; casement/double-hung distinction not shown.

## Regression / detail check
Regression/detail: openings regular; chimney is documented fireplace but oversized/central in silhouette; no invented dormers.
