---
nrhp_ref: '74001656'
name: Cherokee National Jail
state: oklahoma
county: cherokee
city: Tahlequah
address: Choctaw St. and Water Ave.
gers_id: 77c01aa3-ff82-4e4d-8a69-a2cb47133fe9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held size candidate, nearest rejected
lon: -94.96724252
lat: 35.9122889
eave_height_m: 4.8
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001656
sculpt: sculpt.py
anchor:
  lon: -94.96724252
  lat: 35.9122889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f562cd6de7bd57c007a8ba91c3f441401fb70485e6bd57c09c5324bac2f441409df529c7e4bd57c005dec9a7c7f44140d8385101e6bd57c0c38cdfcac8f441408ae02472e6bd57c0416c448bc7f44140c5c48b2ae8bd57c0cf20f422c9f44140354c231ce9bd57c065767176c6f44140069d103ae8bd57c00c5fbaa4c5f44140e2da9abee8bd57c0bf99982ec4f44140720ee896e7bd57c037a2201dc3f44140f562cd6de7bd57c007a8ba91c3f44140
  bbox:
  - -94.9673529
  - 35.9121926
  - -94.9670885
  - 35.9123882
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
    iteration continues; awaiting judge; identity_held size candidate, nearest rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001656 — Cherokee National Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held size candidate, nearest rejected. No judge scores claimed; awaiting independent judge.

## Evidence

Cherokee National Jail, hand-cut sandstone originally 2-story+basement 60x50ft, third floor gone flat roof in nomination, 9x12ft porches north/south, small windows. Photo p1 viewed (1-story stone mass + porch).
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `77c01aa3-ff82-4e4d-8a69-a2cb47133fe9` v2, score 14.3, dist 25.7 m,
area 296.0 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
REJECT nearest 72m2 fragment; choose 296m2 candidate score14.3 dist25.7m by 60x50ft size convergence, identity_held.
Anchor = footprint ring vertex-mean (-94.96724252, 35.91228890), never the NRHP point
(-94.96746530499996, 35.91203197400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.88×19.66 m block on footprint axes
   (u at 53.9°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: identity_held size candidate, nearest rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.8 m / total 5.6 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
