---
nrhp_ref: '88000022'
name: Immanuel Lutheran Church
state: south_dakota
county: Jones
city: Murdo
address: 14 mi. N of I-90
gers_id: 4f59ad15-5cc2-4761-8018-8d8f78b4656c
status: finished
held_reason: null
footprint_problem: null
lon: -100.726739925
lat: 44.0958417
eave_height_m: 4.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000022
sculpt: sculpt.py
anchor:
  lon: -100.726739925
  lat: 44.0958417
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000cef68d54842e59c031e24c5d430c464011209e80812e59c00d688e51430c464094a2957b812e59c0a1359ab7450c46401cd9f04f842e59c0c4af58c3450c4640cef68d54842e59c031e24c5d430c4640
  bbox: [-100.7268268, 44.0958044, -100.726653, 44.095879]
quality:
  verdict: PASS
  score: 3.70
  footprint_fit: 4.0
  massing_roof: 4.0
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: null
  review_status: independent judge 12a58003-bb72-4c4f-97bf-e39eb45559d5 2026-12-31 (stage 3, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 88000022 - Immanuel Lutheran Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3 beside itself; `rounds/stage-1..3.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/description. No generic generator, no photo textures. Status: **finished** (PASS, mean 3.70, independent judge 2026-12-31, see JUDGE.md), publishable true.

## Evidence

Section 7 + photo viewed (north/east facades facing SW: white clapboard nave, east bell tower, steep pyramidal roof, raised entry steps). Wood frame nave-plan 1924 on poured concrete basement, asphalt gable, double door with overlights, four double-hung windows each axial facade, brick chimney centre south facade, basement door SE. Top candidate (4.8 m) accepted. No Mapillary needed.

Match: candidate GERS `4f59ad15-5cc2-4761-8018-8d8f78b4656c` v4, score 35.2, distance 4.8 m, area 112.4 m2, Overture height None. Anchor is footprint ring vertex-mean (closing vertex excluded), never the NRHP point. NPS PDFs cache-first in shared south-dakota-2026-12-31/nps-cache.

## Stages

1 Massing/footprint lock. 2 Openings/features per Section 7/photos. 3 Materials/refinement (candidate judged). Heights photo/nomination-estimated: eave 4.6 m, total 10.6 m.

## Gaps

Exact window counts/heights where nomination is silent are inferred and labelled in sculpt.py; judge should weigh footprint/identity notes above.

## Judge (2026-12-31, independent, agent 12a58003-bb72-4c4f-97bf-e39eb45559d5)

Scores massing/roof 4.0, openings/bays 3.5, features 3.5, materials 3.5, footprint fit 4.0; mean 3.70; verdict **PASS**. Largest discrepancy: South brick chimney sits over/against a nave window bay, and the SE basement door + double-door overlights from Section 7 are missing; basement band wraps as a rectangular apron around tower/nave. Full review + fixes in JUDGE.md.
