---
nrhp_ref: '82003698'
name: Meyer, Maurice, Barracks
state: oklahoma
county: rogers
city: Claremore
address: College Hill
gers_id: 7a43d8ee-c69c-41dc-94ca-e9e5afbe63bf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held named candidate, nearest rejected
lon: -95.63489632
lat: 36.31947226
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003698.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003698.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003698
sculpt: sculpt.py
anchor:
  lon: -95.63489632
  lat: 36.31947226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000721b6899a0e857c00b687d25eb284240b349d97da2e857c0b1c05774eb28424047aaeffca2e857c0c6fb71fbe528424046425bcea5e857c0cbe6bba5e6284240815a0c1ea6e857c0df5d1db6e328424053e2df0ca3e857c074379902e3284240ca1242aca3e857c04d88145edd284240c5b766e1a1e857c05908bcdddc284240b3f0506fa1e857c0ce401b6fe12842409c6c0377a0e857c02e1b423ae1284240e4bf4010a0e857c07345ce67e52842401faadf3ba0e857c03184526ae528424096f4e626a0e857c04908a062e62842403c050a06a1e857c0ba7bca7be6284240721b6899a0e857c00b687d25eb284240
  bbox:
  - -95.635139
  - 36.3192403
  - -95.6347695
  - 36.3196855
publishable: false
footprint_problem: merged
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

# 82003698 — Meyer, Maurice, Barracks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held named candidate, nearest rejected. No judge scores claimed; awaiting independent judge.

## Evidence

1920 Maurice Meyer Hall, 2-story red brick running bond, flat roof, rusticated foundation/white water table, 8x50ft front porch rusticated wall, 4 Ionic columns full entablature pediment, brick friezes, 5 windows SE of porch + 4 SW per floor. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `7a43d8ee-c69c-41dc-94ca-e9e5afbe63bf` v2, score 1.2, dist 38.8 m,
area 741.7 m², sources OpenStreetMap, Microsoft ML Buildings, name Meyer Hall.
REJECT nearest Taylor Center 3894m2 merged/new; choose named 'Meyer Hall' score1.2 dist38.8m area742 by name convergence, identity_held.
Anchor = footprint ring vertex-mean (-95.63489632, 36.31947226), never the NRHP point
(-95.63540499899995, 36.31915737200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 47.98×31.74 m block on footprint axes
   (u at 78.1°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held named candidate, nearest rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.6 m / total 8.6 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
