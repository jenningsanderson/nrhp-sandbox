---
nrhp_ref: '76001557'
name: Indian University of Tahlequah
state: oklahoma
county: cherokee
city: Tahlequah
address: 320 Academy
gers_id: 07aabf10-b873-4216-9db3-1817f668aa37
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held named candidate, nearest rejected
lon: -94.972674
lat: 35.91836661
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001557
sculpt: sculpt.py
anchor:
  lon: -94.972674
  lat: 35.91836661
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cefdd5e33ebe57c07558e1968ff541408b33863941be57c02112cf2390f54140c74b378941be57c0dccd9daa8cf5414092802c9f40be57c07d6940738cf5414050d6b9b340be57c0c51b3e8e8bf541400941fd1d40be57c059ad026b8bf54140b62b990840be57c02338e4558cf54140091687333fbe57c0d61066248cf54140cefdd5e33ebe57c07558e1968ff54140
  bbox:
  - -94.97275
  - 35.9183172
  - -94.9725885
  - 35.9184613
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
    iteration continues; awaiting judge; identity_held named candidate, nearest rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001557 — Indian University of Tahlequah

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held named candidate, nearest rejected. No judge scores claimed; awaiting independent judge.

## Evidence

Indian University of Tahlequah / Bacone House, 2-story nearly square brick structure modernised siding, 4 rooms/floor, front+back porches wood cornices/trim, composition roof, two-tier front porch columns in photo p1.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `07aabf10-b873-4216-9db3-1817f668aa37` v1, score 12.6, dist 27.4 m,
area 163.2 m², sources OpenStreetMap, name The Bacone House.
REJECT nearest unnamed 179m2; choose named 'The Bacone House' score12.6 dist27.4m area163 by name convergence, identity_held.
Anchor = footprint ring vertex-mean (-94.97267400, 35.91836661), never the NRHP point
(-94.97250296999994, 35.91810636100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.8×13.04 m block on footprint axes
   (u at 83.3°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course. Addresses judge's largest discrepancy ("identity/footprint held: identity_held named candidate, nearest rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.6 m / total 9.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
