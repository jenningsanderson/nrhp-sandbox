---
nrhp_ref: '93000155'
name: Thompson, Joseph M., House
state: oklahoma
county: cherokee
city: Tahlequah
address: 300 S. College Ave.
gers_id: 540c329c-330d-4fda-b9c6-c1b7b034284b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held named candidate, NRHP point offset
lon: -94.97393404
lat: 35.91149018
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000155
sculpt: sculpt.py
anchor:
  lon: -94.97393404
  lat: 35.91149018
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005efef96c53be57c08abc9b5dadf441405d6bef5355be57c0d0f29771aef44140ec6af29455be57c07851aa33adf441404b87985c56be57c0425255b2adf44140a4422be656be57c06d95bb2aabf4414039d78bfc55be57c0c60ecfb7aaf44140c28c841156be57c038f8c264aaf44140c9dcc6b054be57c0d9db1c9da9f44140bd8dcd8e54be57c0500c7f3caaf44140d58d1c8e53be57c0bb945faba9f44140b289271653be57c09cffb2d6abf4414082bdd3ae53be57c07e141a2dacf441405efef96c53be57c08abc9b5dadf44140
  bbox:
  - -94.9740539
  - 35.9114262
  - -94.9738212
  - 35.9115736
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
    iteration continues; awaiting judge; identity_held named candidate, NRHP point
    offset
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000155 — Thompson, Joseph M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held named candidate, NRHP point offset. No judge scores claimed; awaiting independent judge.

## Evidence

Joseph M. Thompson House, asymmetrical clapboard cross-gabled steep roof, sandstone foundation, brick chimneys, NE/NW porches, east bay + north oriel hipped roofs brackets, jerkinhead gables wide eaves scroll brackets, fish-scale/diamond shingles, Eastlake entry porch. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `540c329c-330d-4fda-b9c6-c1b7b034284b` v2, score 18.9, dist 272.4 m,
area 218.4 m², sources OpenStreetMap, Microsoft ML Buildings, name Thompson House.
REJECT near houses at offset NRHP point; choose named 'Thompson House' score18.9 dist272m area218 at 300 S College geography by name/address convergence, identity_held point offset.
Anchor = footprint ring vertex-mean (-94.97393404, 35.91149018), never the NRHP point
(-94.97609680599999, 35.91334173000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.95×15.22 m block on footprint axes
   (u at -9.1°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held named candidate, NRHP point offset") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 6.6 m / total 9.6 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
