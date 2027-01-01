---
nrhp_ref: '05001002'
name: Alston--Bedwell House
state: oklahoma
county: cherokee
city: Tahlequah
address: 315 N. State
gers_id: 897bdf3c-985c-4ecc-8c72-3a527efcce7f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held size candidate, nearest fragment
  rejected
lon: -94.9744185
lat: 35.91653201
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001002
sculpt: sculpt.py
anchor:
  lon: -94.9744185
  lat: 35.91653201
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006c4bd3565bbe57c05810148953f54140b2c34e675dbe57c099130f8354f54140e81b2cf75dbe57c01ea2766451f541405ff0694e5ebe57c09b4d918d51f541408e1546c45ebe57c08ad46afe4ef541405aaf33cf5bbe57c0de0610994df541402ba1606b5bbe57c096f2b5c24ff54140a1bab9f85bbe57c019d1d10550f541406c4bd3565bbe57c05810148953f54140
  bbox:
  - -94.9745341
  - 35.9164306
  - -94.9743249
  - 35.9166416
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held size candidate, nearest fragment
    rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001002 — Alston--Bedwell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held size candidate, nearest fragment rejected. No judge scores claimed; awaiting independent judge.

## Evidence

1906 Alston-Bedwell House, 1.5/2-story wood-frame Queen Anne Free Classic, yellow clapboard, large side gable lower cross gables offset front, hipped dormer, inset porch Tuscan columns, Queen Anne windows, dentils/brackets, interior end chimneys corbelled. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `897bdf3c-985c-4ecc-8c72-3a527efcce7f` v4, score 22.6, dist 17.4 m,
area 277.8 m², sources Microsoft ML Buildings, name None.
REJECT nearest 57m2 fragment; choose 278m2 candidate score22.6 dist17.4m by size convergence, identity_held.
Anchor = footprint ring vertex-mean (-94.97441850, 35.91653201), never the NRHP point
(-94.97462898999999, 35.916701240000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.81×23.24 m block on footprint axes
   (u at 38.5°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held size candidate, nearest fragment rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 5.6 m / total 8.6 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
