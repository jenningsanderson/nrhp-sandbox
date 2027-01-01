---
nrhp_ref: '85000618'
name: French-Parks House
state: oklahoma
county: cherokee
city: Tahlequah
address: 209 W. Keetoowah St.
gers_id: fccfaef8-57fe-4a65-8b4b-95cc952b6af1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held small margin
lon: -94.97343155
lat: 35.91249673
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000618
sculpt: sculpt.py
anchor:
  lon: -94.97343155
  lat: 35.91249673
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bc81b8614abe57c0dea74f17cef44140379490fe4dbe57c0660f5949d0f441403d7fdaa84ebe57c01a7e816acdf44140749b70af4cbe57c050977b37ccf44140afca2a114dbe57c075e95f92caf44140333c516d4bbe57c0b7685c93c9f44140bc81b8614abe57c0dea74f17cef44140
  bbox:
  - -94.973551
  - 35.9124016
  - -94.9732899
  - 35.9126064
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held small margin
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000618 — French-Parks House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held small margin. No judge scores claimed; awaiting independent judge.

## Evidence

French-Parks House, L-shaped modified Gothic brick on 30in stone foundation, ~4500sqft, high-pitched roof, marble quoins, five 5-window bays, five fireplaces, redwood verandas/windows/bays, columned entry porch 209. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `fccfaef8-57fe-4a65-8b4b-95cc952b6af1` v4, score 36.7, dist 3.3 m,
area 276.7 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score36.7 dist3.3m area277 margin4.9 over 193m2 neighbour; L footprint plausible, identity_held small margin.
Anchor = footprint ring vertex-mean (-94.97343155, 35.91249673), never the NRHP point
(-94.97330747099994, 35.912576243000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.8×18.19 m block on footprint axes
   (u at -39.5°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held small margin") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.0 m / total 10.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
