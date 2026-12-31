---
nrhp_ref: '88000483'
name: Redding, William, House
state: new-mexico
county: grant
city: Mimbres
address: Off NM 61
gers_id: bcfe41c1-d655-4683-929a-e32e1c679d65
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.9817902
lat: 32.8546546
eave_height_m: 3.2
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000483
sculpt: sculpt.py
anchor:
  lon: -107.9817902
  lat: 32.8546546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce2335a3d5fe5ac0729e5676666d4040f7b64f7dd6fe5ac025355948656d40409f9f98abd5fe5ac0a38a879c636d4040750c7ed1d4fe5ac0f0f384ca646d4040ce2335a3d5fe5ac0729e5676666d4040
  bbox:
  - -107.9818414
  - 32.8546024
  - -107.9817394
  - 32.8546894
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000483 — Redding, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Turn-of-century 5-room single-file stuccoed adobe, corrugated gabled + shed rear additions, concrete skirt, 6/6 double-hung singly/pairs, 2 single front doors, unstuccoed adobe garage room north, ornamental fence front (not modelled). Photo 33 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `bcfe41c1-d655-4683-929a-e32e1c679d65` v4, score 29.7, dist 10.3 m,
area 45.5 m², sources Microsoft ML Buildings, Overture name None.
Nearest 10.3m score 29.7 assumptive; 46m2 footprint is a fragment - the 282m2 candidate 17.8m away is the Mimbres School footprint (shared claim rejected). Model at photo scale, flagged.
Anchor = footprint ring vertex-mean (-107.9817902, 32.8546546), never the NRHP point
(-107.98173107699995, 32.85451931500006).
Footprint problem: fragment footprint 46m2; assumptive match.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×7 m main block on footprint axes
   (u at 180°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 5 front bays, 2 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.2 m / total 4.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Roof pitch lowered (total 4.8->4.15 m); unstuccoed adobe garage room added at north/left with shed roof and wide opening; concrete skirt; paired 6/6 front windows, two front doors retained.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

House shortened; garage room re-toned pale unstuccoed adobe with course lines, eave beam, lintelled double opening and side window.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
