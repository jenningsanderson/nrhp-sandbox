---
nrhp_ref: '04000525'
name: Chelsea Motel
state: oklahoma
county: rogers
city: Chelsea
address: Jct. First and OK 66
gers_id: ccfdfc2c-3d45-42c4-93a2-8849230d3622
overture_version: 2
status: finished
held_reason: null
lon: -95.426259
lat: 36.5375358
eave_height_m: 3.1
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000525
sculpt: sculpt.py
anchor:
  lon: -95.426259
  lat: 36.5375358
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000041f9163147db57c015b3147fca4442401d7f582547db57c0caba2473d1444240e77c676a48db57c0caba2473d1444240e7aa798e48db57c015b3147fca44424041f9163147db57c015b3147fca444240
  bbox:
  - -95.4263035
  - 36.5374297
  - -95.4262174
  - 36.5376419
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000525 — Chelsea Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

1936 Ranch motel, rectangular ~75x16ft, six units, wood west front/stucco other elevations, gable asphalt roof eave overhang on five square piers over concrete walk, paired double-hung end windows, CHELSEA MOTEL sign. Photos p1 sign/p3 side viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `ccfdfc2c-3d45-42c4-93a2-8849230d3622` v2, score 55.7, dist 6.0 m,
area 168.7 m², sources OpenStreetMap, Microsoft ML Buildings, name old Chelsea Motel.
score55.7 dist6m area169 named 'old Chelsea Motel'; 23.6x7.4m vs 22.9x4.9m nomination (porch/walk in footprint).
Anchor = footprint ring vertex-mean (-95.42625900, 36.53753580), never the NRHP point
(-95.42615281999997, 36.537484289000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.16×7.3 m block on footprint axes
   (u at 88.6°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.

Heights eave 3.1 m / total 4.6 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
