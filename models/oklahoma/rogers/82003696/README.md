---
nrhp_ref: '82003696'
name: Belvidere, The
state: oklahoma
county: rogers
city: Claremore
address: 109 N. Chickasaw Ave.
gers_id: eaf7ed74-c653-40b8-80b6-bb43854256ef
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.61027495
lat: 36.31109438
eave_height_m: 9.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003696.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003696.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003696
sculpt: sculpt.py
anchor:
  lon: -95.61027495
  lat: 36.31109438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001d4afe710ce757c0b2fc5470d327424039ca66b30fe757c010e5b0a0d5274240989e550b11e757c04efb9c71d02742407c1eedc90de757c05b536a40ce2742401d4afe710ce757c0b2fc5470d3274240
  bbox:
  - -95.6104153
  - 36.3109818
  - -95.6101346
  - 36.3112069
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003696 — Belvidere, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; footprint oversize vs nomination dims. No judge scores claimed; awaiting independent judge.

## Evidence

1902 Belvidere, 3-story 42x42ft red/yellow brick Victorian Gothic, round front turrets conical roofs + square rear turrets pyramidal, hip roof, 3-tier front porch between turrets 4 Doric columns/floor balustraded decks, porte-cochere NE, stone lintels, 2 interior chimneys. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `eaf7ed74-c653-40b8-80b6-bb43854256ef` v4, score 90.0, dist 0.0 m,
area 366.2 m², sources Microsoft ML Buildings, name None.
score90 point-in area366; footprint 21.9x21.5m oversize vs 12.8x12.8m house (turrets/porch/porte-cochere/ML), identity confident, footprint oversize flagged.
Anchor = footprint ring vertex-mean (-95.61027495, 36.31109438), never the NRHP point
(-95.61041047899994, 36.31105393300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.48×21.11 m block on footprint axes
   (u at -14.3°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("footprint too-big: footprint oversize vs nomination dims") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 9.6 m / total 12.4 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
