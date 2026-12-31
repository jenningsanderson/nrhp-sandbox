---
nrhp_ref: '88000491'
name: Mimbres School
state: new-mexico
county: grant
city: Mimbres
address: E of NM 61 and Forest Rt. 73
gers_id: eefe63a6-1897-47c0-87c4-4ac7ba672964
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.98171642
lat: 32.8548027
eave_height_m: 3.8
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000491.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000491.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000491
sculpt: sculpt.py
anchor:
  lon: -107.98171642
  lat: 32.8548027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d679afb5d2fe5ac0770d9f19696d4040639ef06dd5fe5ac0d9c067356e6d4040a4703d0ad7fe5ac034b67cc96b6d4040164cfc51d4fe5ac0d102b4ad666d4040d679afb5d2fe5ac0770d9f19696d4040
  bbox:
  - -107.981875
  - 32.854696
  - -107.9816107
  - 32.8549258
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000491 — Mimbres School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1890s stuccoed adobe school, corrugated metal gabled roofs, wood shingles in gables, 6/1 and 6/6 double-hung singly/tandem, double doors with transom, central front gable in photo, adobe room added north rear 1985, ornamental fence/sheds not modelled. Photo 35 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `eefe63a6-1897-47c0-87c4-4ac7ba672964` v4, score 34.6, dist 5.4 m,
area 281.8 m², sources Microsoft ML Buildings, Overture name None.
Nearest 5.4m score 34.6; 282m2 footprint larger than school alone (may include rear addition/yard structures), model at school scale.
Anchor = footprint ring vertex-mean (-107.98171642, 32.8548027), never the NRHP point
(-107.98174615899995, 32.85496973800008).
Footprint problem: footprint oversize vs school; may merge additions.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18×10 m main block on footprint axes
   (u at 90°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.8 m / total 5.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Central front gable enlarged to full-height, protruding, taller than lowered flanking wing roofs, with wood-shingle gable field, double door + transom + gable window; tandem wing windows.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Shingle field clipped to gable triangle with tapering courses; body shallowed, wing roofs lowered, rear addition demoted.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
