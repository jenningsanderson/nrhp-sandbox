---
nrhp_ref: '74001657'
name: Cherokee Supreme Court Building
state: oklahoma
county: cherokee
city: Tahlequah
address: Keetoowah St. and Water Ave.
gers_id: 29a42ccb-8a57-4062-b50e-8922f5dbd5e8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged/oversize footprint
lon: -94.96668324
lat: 35.91327184
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001657
sculpt: sculpt.py
anchor:
  lon: -94.96668324
  lat: 35.91327184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000fa8c5594dcbd57c0c0f68205e6f4414019da4af9dabd57c09c20a0b1e5f44140c091e5c9dabd57c0cbb2710ee8f441407d96e7c1ddbd57c05925a2a9e8f44140c48a64d9ddbd57c060baff7ee7f44140a53d6f74dfbd57c01850b9d3e7f44140e110058edfbd57c072b55f88e6f44140db954c04e0bd57c04e69b3a0e6f44140f90a1c1ae0bd57c08bb5ae87e5f441406add06b5dfbd57c097bf8c73e5f44140f9aef7d1dfbd57c0f1f62004e4f44140ffe7305fdebd57c09d9ca1b8e3f44140c4149b45debd57c0087b6efce4f441405fdf98afdcbd57c0796462a9e4f44140fa8c5594dcbd57c0c0f68205e6f44140
  bbox:
  - -94.9668031
  - 35.9131995
  - -94.9664788
  - 35.9133503
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged/oversize footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001657 — Cherokee Supreme Court Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held merged/oversize footprint. No judge scores claimed; awaiting independent judge.

## Evidence

1844 Cherokee Supreme Court, plain 2-story brick 34x28.7ft sandstone foundation, composition shingle hip roof altered roofline, 4 double-hung windows per wall 2 up/2 down wood frames/sills, doors front/back. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `29a42ccb-8a57-4062-b50e-8922f5dbd5e8` v2, score 26.9, dist 13.1 m,
area 289.0 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score26.9 dist13.1m area289; footprint merged/oversize vs 91m2 building, identity_held merged.
Anchor = footprint ring vertex-mean (-94.96668324, 35.91327184), never the NRHP point
(-94.96690547999998, 35.91314091400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.51×15.76 m block on footprint axes
   (u at 7.6°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("identity/footprint held: identity_held merged/oversize footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.6 m / total 8.8 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
