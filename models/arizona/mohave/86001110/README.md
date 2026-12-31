---
nrhp_ref: '86001110'
name: Anderson, Max J., House
state: arizona
county: mohave
city: Kingman
address: 523 Pine St.
gers_id: c1fdc8b8-f197-4c20-a735-e1021b9bc20f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; duplicate GERS c1fdc8b8 also claimed by 86001145; score 8.9
  reassignment unresolved
lon: -114.0494961
lat: 35.19212692
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001110
sculpt: sculpt.py
anchor:
  lon: -114.0494961
  lat: 35.19212692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000918543ca2a835cc05e81e84999984140ba1bfadd2a835cc0be5b0f15999841401f0ce13d2c835cc0816b38769a984140543310702d835cc06502d946979841406101a7d22a835cc04951c2a794984140c15197312a835cc060bb6a54969841407f34f7eb29835cc08adef30d96984140c126214729835cc02f0384c597984140918543ca2a835cc05e81e84999984140
  bbox:
  - -114.0496483
  - 35.1920366
  - -114.0493944
  - 35.1922138
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; duplicate GERS c1fdc8b8 also claimed by 86001145; score 8.9
    reassignment unresolved
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001110 — Anderson, Max J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1927 Period Revival (English influence) stone house 50x40ft, gable shingle roof boxed/open eaves, multi-light double-hung+casement, entry recessed under front gable-roof porch, rear hip-roof porch, 2 stone chimneys, stone foundation/rock wall. Text PDF not digitized; inventory form+photo in Photos PDF read/viewed.

## Match decision

Chosen GERS `c1fdc8b8-f197-4c20-a735-e1021b9bc20f` v2, score 8.9, dist 31.1 m,
area 233.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest 12.9m2 shed at 25.7m explicitly rejected (size). Chosen 233.3m2 (18.9x13.4m, house+porches vs 50x40ft) dist31.1m score8.9: reassignment by size/address convergence only, identity_held strongly; no candidate >=34 or <=25m.
Anchor = footprint ring vertex-mean (-114.04949610, 35.19212692), never the NRHP point
(-114.04905903999997, 35.19218511400004). Identity confidence: held/assumptive — flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×13.4 m block on footprint axes (u at -31.3°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): stone coursing/foundation, recessed entry between porch cheeks, multi-light rhythm, rock yard wall and open-eave brackets strengthened; duplicate-GERS identity remains unresolved and held for coordinator/re-judge. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 3.8 m / total 6.2 m from form stories + photo proportion.
Palette wall [0.6, 0.55, 0.48, 1] / roof [0.42, 0.38, 0.35, 1] / accent [0.3, 0.26, 0.22, 1], texture stone, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001110 Anderson, Max J., House (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/1 = 2.60
Verdict: HELD
Largest discrepancy: IDENTITY: chosen GERS c1fdc8b8-f197-4c20-a735-e1021b9bc20f is also claimed by 86001145 (az3-3); duplicate claim unresolved
footprintProblem: wrong-building

## Critique
Model itself (gable shingle roof, front gable porch, rear hip porch, two stone chimneys) is a plausible Period Revival stone house, but identity is not defensible yet: score 8.9, 31.1 m, no candidate >=34 or <=25 m, and the same GERS is claimed by 86001145 in tranche az3-3. One of the two claims must yield; do not pass until coordinator resolves which house this footprint is. Text PDF not digitized; form+photo only.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/1 = 2.60
Verdict: HELD
Largest discrepancy: IDENTITY: chosen GERS c1fdc8b8-f197-4c20-a735-e1021b9bc20f is also claimed by 86001145; duplicate claim unresolved
footprintProblem: wrong-building

### Critique
Stone coursing/foundation, recessed entry between porch cheeks, multi-light rhythm and open-eave brackets strengthen the Period Revival stone-house model itself, but score 8.9 at 31.1 m with no candidate >=34 or <=25 m and the same GERS claimed by 86001145 means identity is not defensible. Coordinator must resolve which house this footprint is; do not pass. Text not digitized, form+photo only.

### Regression / detail check
Vs stage-3: regression—rock yard wall renders as a long ramp-like slab protruding from the house. Windows regular; gable/porch/chimney silhouette plausible, but identity failure overrides geometry.
