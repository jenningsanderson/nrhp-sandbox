---
nrhp_ref: '95000042'
name: Claremore Auto Dealership
state: oklahoma
county: rogers
city: Claremore
address: 625 W. Will Rogers Blvd.
gers_id: 0c037bf7-6fab-4c3a-9b1a-fbc824868f57
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held size/shape candidate, nearest
  fragment rejected
lon: -95.61710483
lat: 36.31265708
eave_height_m: 4.2
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000042
sculpt: sculpt.py
anchor:
  lon: -95.61710483
  lat: 36.31265708
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e1af6e6182e757c05b858373fc2742400c94145880e757c0a95615d0fa2742400ed4ced57be757c0dd94f25a0928424008cfdfdf7be757c019517f6209284240d9ee1ea07be757c01f6adb300a284240612bb2e77ce757c05a68e7340b284240017f9d407de757c03003df7e0a284240fb90b75c7de757c0e33785950a284240cb0347b87fe757c010035dfb0228424006a62e7480e757c0b7b75b92032842404d52f41b81e757c0b8054b7501284240fa0e7ee280e757c0291d514601284240e1af6e6182e757c05b858373fc274240
  bbox:
  - -95.6173328
  - 36.3123417
  - -95.6169205
  - 36.312842
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held size/shape candidate, nearest
    fragment rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000042 — Claremore Auto Dealership

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held size/shape candidate, nearest fragment rejected. No judge scores claimed; awaiting independent judge.

## Evidence

c.1930 Claremore Auto Dealership, 1-story L-shaped Pueblo Deco stucco, red tile parapet coping, crenelated pilasters, diamond/ziggurat tile motifs, 3 service bays shorter leg aluminum overhead doors alternating 12-light casements, showroom windows, red brick rear. Photos p1 front/p3 rear viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `0c037bf7-6fab-4c3a-9b1a-fbc824868f57` v2, score 1.2, dist 38.8 m,
area 629.5 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
REJECT nearest 87m2 strip fragment; choose L-shaped 630m2 candidate score1.2 dist38.8m by size/shape convergence, identity_held.
Anchor = footprint ring vertex-mean (-95.61710483, 36.31265708), never the NRHP point
(-95.61748722599998, 36.31288189900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 57.79×16.07 m block on footprint axes
   (u at 57.5°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: identity_held size/shape candidate, nearest fragment rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.2 m / total 5.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
