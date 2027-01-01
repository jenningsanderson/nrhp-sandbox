---
nrhp_ref: '03000516'
name: Tahlequah Carnegie Library
state: oklahoma
county: cherokee
city: Tahlequah
address: 120 S. College
gers_id: a24de419-75b8-4d76-851b-616925a19525
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.97313369
lat: 35.91329171
eave_height_m: 5.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000516
sculpt: sculpt.py
anchor:
  lon: -94.97313369
  lat: 35.91329171
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000867c2b6d4cbe57c0659cd035ddf441405897097547be57c0841d1032daf441409b8ccf0946be57c00a8d1656e0f441405f40d42247be57c010786000e1f4414006291d5146be57c061f48189e4f4414052921a7f47be57c0b4d83741e5f441409aa03ce246be57c0778604e7e7f441406503441c46be57c0bfc2386ee7f441401e577e7445be57c03bd8ac44eaf44140f4eb3d4b46be57c058d7b2c6eaf44140e86e320546be57c01081d9f3ebf4414088eaf70e48be57c0d462f030edf44140a5a4e25a48be57c0584744e7ebf44140c9bfe0e448be57c07b1d273becf441406941de6149be57c0112bed1eeaf44140bd70e7c248be57c0351b75bee9f44140696ff08549be57c07ebf3d74e6f44140ce797c314abe57c0968b42dce6f44140867c2b6d4cbe57c0659cd035ddf44140
  bbox:
  - -94.9734147
  - 35.9129088
  - -94.9729892
  - 35.9134885
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000516 — Tahlequah Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; merged library complex footprint. No judge scores claimed; awaiting independent judge.

## Evidence

1905 Tahlequah Carnegie Library, 1-story brownish-red brick ~54x51ft, flat parapetted asphalt roof, wide metal cornice, rusticated limestone foundation, full-height pedimented portico 2 round Doric columns, dentil tympanum, large casements stone keystones, 1978 connector + new library 108x89ft behind. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `a24de419-75b8-4d76-851b-616925a19525` v2, score 55.6, dist 3.4 m,
area 1294.7 m², sources OpenStreetMap, name Tahlequah Public Library.
score55.6 dist3.4m area1295 named Tahlequah Public Library; merged original+connector+new building, merged flagged.
Anchor = footprint ring vertex-mean (-94.97313369, 35.91329171), never the NRHP point
(-94.97299308599997, 35.91330256900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 61.89×32.88 m block on footprint axes
   (u at 82.8°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("footprint merged: merged library complex footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 5.2 m / total 6.4 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
