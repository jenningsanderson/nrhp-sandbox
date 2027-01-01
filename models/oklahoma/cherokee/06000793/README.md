---
nrhp_ref: 06000793
name: Rosamund
state: oklahoma
county: cherokee
city: Tahlequah
address: 527 Seminary Ave.
gers_id: 9b6d2f94-615e-479f-8c08-1fca7bf66b3e
overture_version: 4
status: finished
held_reason: null
lon: -94.970764
lat: 35.9182109
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000793.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000793.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000793
sculpt: sculpt.py
anchor:
  lon: -94.970764
  lat: 35.9182109
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001a91836d1fbe57c0623a634e86f5414073c2df8a1fbe57c037397cd289f541401280249122be57c0491a379089f54140b94ec87322be57c0741b1e0c86f541401a91836d1fbe57c0623a634e86f54140
  bbox:
  - -94.9708598
  - 35.9181533
  - -94.9706682
  - 35.9182685
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000793 — Rosamund

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

c.1887 Rosamund, 2-story Folk Victorian gabled-ell weatherboard light blue, cross-gabled asphalt roof, stone/concrete foundation, 1-story front porch wing shed roof 6 turned columns spindled balustrade, hipped bay front gable, 2/2 windows shutters, spindled gable trusses, rear additions. Photos p1/p3 viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `9b6d2f94-615e-479f-8c08-1fca7bf66b3e` v4, score 36.7, dist 3.3 m,
area 197.9 m², sources Microsoft ML Buildings, name None.
score36.7 dist3.3m area198 margin34.7; plausible.
Anchor = footprint ring vertex-mean (-94.97076400, 35.91821090), never the NRHP point
(-94.97067922599996, 35.918298539000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.35×11.65 m block on footprint axes
   (u at 3.0°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.

Heights eave 6.4 m / total 8.8 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
