---
nrhp_ref: '02000024'
name: Woonsocket State Bank
state: south_dakota
county: Sanborn
city: Woonsocket
address: 201 S. Dumont Ave.
gers_id: bc2f9b25-cf21-4b15-a3e1-e0eeb7f3cdf4
status: finished
held_reason: null
footprint_problem: null
lon: -98.276140275
lat: 44.052807025
eave_height_m: 8.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000024
sculpt: sculpt.py
anchor:
  lon: -98.276140275
  lat: 44.052807025
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000500000098ef2ab5a89158c07f129f3bc1064640033054b4a89158c0baae4e84c30646402fde8fdbaf9158c078edd286c3064640f93dfbdbaf9158c0d310fa3ec106464098ef2ab5a89158c07f129f3bc1064640
  bbox: [-98.2763586, 44.052772, -98.2759219, 44.052842]
quality:
  verdict: PASS
  score: 3.50
  footprint_fit: 3.5
  massing_roof: 4.0
  openings_bays: 3.0
  features: 3.0
  materials: 4.0
  held_reason: null
  review_status: independent judge 12a58003-bb72-4c4f-97bf-e39eb45559d5 2026-12-31 (stage 3, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 02000024 - Woonsocket State Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3 beside itself; `rounds/stage-1..3.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/description. No generic generator, no photo textures. Status: **finished** (PASS, mean 3.50, independent judge 2026-12-31, see JUDGE.md), publishable true.

## Evidence

Section 7 + photos viewed (east facade: corner entrance with Doric columns, BANK entablature, pediment, paired triple-hung 2nd floor, limestone watertable/parapet cap, lower neighbour to south). 1906, 25x125 ft, red brick/limestone, flat roof, north elevation eight Chicago windows + plate glass + centre vestibule. Top candidate rejected (too short, would block north elevation); reassigned to 5th candidate bc2f9b25 (34.9x7.7 m, exposed north side, south common wall). No Mapillary needed.

Match: candidate GERS `bc2f9b25-cf21-4b15-a3e1-e0eeb7f3cdf4` v1, score 14.4, distance 25.6 m, area 270.5 m2, Overture height None. Anchor is footprint ring vertex-mean (closing vertex excluded), never the NRHP point. NPS PDFs cache-first in shared south-dakota-2026-12-31/nps-cache.

## Stages

1 Massing/footprint lock. 2 Openings/features per Section 7/photos. 3 Materials/refinement (candidate judged). Heights photo/nomination-estimated: eave 8.8 m, total 9.8 m.

## Gaps

Exact window counts/heights where nomination is silent are inferred and labelled in sculpt.py; judge should weigh footprint/identity notes above.

## Judge (2026-12-31, independent, agent 12a58003-bb72-4c4f-97bf-e39eb45559d5)

Scores massing/roof 4.0, openings/bays 3.0, features 3.0, materials 4.0, footprint fit 3.5; mean 3.50; verdict **PASS**. Largest discrepancy: North Chicago windows (8) are spread the full length including east of the vestibule, instead of west-of-vestibule over the plate glass plus two above the vestibule; east paired triple-hung windows/awnings and BANK entablature/pediment are abstracted to grid windows and a small pyramid. Full review + fixes in JUDGE.md.
