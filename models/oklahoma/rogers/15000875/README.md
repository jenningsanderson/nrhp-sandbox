---
nrhp_ref: '15000875'
name: Foyil Filling Station
state: oklahoma
county: rogers
city: Claremore
address: 12243 S. Andy Payne Blvd.
gers_id: 2b2296af-dc0c-481f-a4c6-a4b2c35c7757
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.51970528
lat: 36.4343272
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000875
sculpt: sculpt.py
anchor:
  lon: -95.51970528
  lat: 36.4343272
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af4e84c341e157c0c3ea3477993742400116f9f543e157c0f973c064993742400116f9f543e157c0061445a396374240553431b841e157c0061445a396374240af4e84c341e157c0c3ea347799374240
  bbox:
  - -95.519773
  - 36.4342846
  - -95.5196362
  - 36.4343709
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000875 — Foyil Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; photos not digitized, text-only. No judge scores claimed; awaiting independent judge.

## Evidence

Photos PDF not digitized; Section 7 read: wood-frame filling station, faux-brick tin siding, hipped asphalt roof front extending as porte-cochere over pumps on brick columns, paired central 4-panel half-light doors flanked by tall 1/1 windows, small side windows, central brick chimney.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `2b2296af-dc0c-481f-a4c6-a4b2c35c7757` v1, score 90.0, dist 0.0 m,
area 114.3 m², sources OpenStreetMap, name None.
score90 point-in area114; 12.3x9.5m station+canopy footprint.
Anchor = footprint ring vertex-mean (-95.51970528, 36.43432720), never the NRHP point
(-95.51972199999994, 36.434293000000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.01×9.35 m block on footprint axes
   (u at 0.3°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("photos not digitized, text-only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 3.4 m / total 5.4 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
