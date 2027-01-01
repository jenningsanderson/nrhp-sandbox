---
nrhp_ref: 03000876
name: Verdigris Club Lodge
state: oklahoma
county: rogers
city: Catoosa
address: 27795 S. Skelly Dr.
gers_id: 57e00d9c-c157-48c6-b6f4-c04c6f22c248
overture_version: 4
status: finished
held_reason: null
lon: -95.62910128
lat: 36.21210642
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000876
sculpt: sculpt.py
anchor:
  lon: -95.62910128
  lat: 36.21210642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000001eb820b43e857c0cf280241251b424038d66ab441e857c0648cb4f9241b4240449b2d6a41e857c0fdfc529a281b4240b94cf2c844e857c0fde2ad4e291b4240fa809b2045e857c0c3c2ff0c251b42408484831843e857c0c438c9a0241b424001eb820b43e857c0cf280241251b4240
  bbox:
  - -95.6292192
  - 36.2120553
  - -95.6289926
  - 36.2121981
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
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

# 03000876 — Verdigris Club Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

Two-story+basement Swiss Chalet native-stone lodge, cross roof hipped N/S + gabled E/W projection, wide eaves, south terrazzo porch with balcony on stone piers/timber posts, paired 3-light casements with clerestories, massive west chimney, brown clapboard upper north section. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `57e00d9c-c157-48c6-b6f4-c04c6f22c248` v4, score 39.1, dist 0.9 m,
area 254.0 m², sources Microsoft ML Buildings, name None.
score39.1 dist0.9m area254 margin20.5; 19.1x14.8m vs nomination ~75x40ft cross plan, ML footprint plausible.
Anchor = footprint ring vertex-mean (-95.62910128, 36.21210642), never the NRHP point
(-95.62914867799998, 36.212052381000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.71×14.51 m block on footprint axes
   (u at -5.6°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.

Heights eave 6.4 m / total 9.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
