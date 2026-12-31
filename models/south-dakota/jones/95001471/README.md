---
nrhp_ref: '95001471'
name: Freier Round Barn
state: south_dakota
county: Jones
city: Draper
address: 2 mi. N and 2 mi. E of Draper
gers_id: 9d707288-47e0-4252-a4c1-8fd8c2a2954b
status: finished
held_reason: null
footprint_problem: wrong-shape
lon: -100.4829776
lat: 43.9519488125
eave_height_m: 5.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001471
sculpt: sculpt.py
anchor:
  lon: -100.4829776
  lat: 43.9519488125
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000a76329ede81e59c0a2027168dbf94540ff188403eb1e59c00d71ac8bdbf94540dbe3e02deb1e59c07506465ed6f9454089daecfee71e59c03f219628d6f94540f5ec03dae71e59c096e425a4daf945401e24fa6be81e59c090df36aedaf94540e27e7676e81e59c026016a6ad9f94540b29b19fde81e59c08b3ca473d9f94540a76329ede81e59c0a2027168dbf94540
  bbox: [-100.4831042, 43.9518481, -100.4829011, 43.9520125]
quality:
  verdict: PASS
  score: 3.60
  footprint_fit: 3.0
  massing_roof: 4.0
  openings_bays: 3.5
  features: 3.5
  materials: 4.0
  held_reason: null
  review_status: independent judge 12a58003-bb72-4c4f-97bf-e39eb45559d5 2026-12-31 (stage 3, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 95001471 - Freier Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3 beside itself; `rounds/stage-1..3.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/description. No generic generator, no photo textures. Status: **finished** (PASS, mean 3.60, independent judge 2026-12-31, see JUDGE.md), publishable true.

## Evidence

Section 7 + photos viewed (red round barn, conical roof, square windows, large sliding door). True-round 60 ft diameter two-story 1918 catalog barn, concrete foundation ~3 ft, vertical red steel siding matching original board-and-batten, 1941 conical wood-shingle roof replacing gambrel, 18 four-pane windows, large south sliding door + E/N/W split doors. Top candidate accepted (height 9.27 m matches); circle modelled inside squared envelope. No Mapillary needed.

Match: candidate GERS `9d707288-47e0-4252-a4c1-8fd8c2a2954b` v4, score 35.5, distance 4.5 m, area 250.6 m2, Overture height 9.265048027038574. Anchor is footprint ring vertex-mean (closing vertex excluded), never the NRHP point. NPS PDFs cache-first in shared south-dakota-2026-12-31/nps-cache.

## Stages

1 Massing/footprint lock. 2 Openings/features per Section 7/photos. 3 Materials/refinement (candidate judged). Heights photo/nomination-estimated: eave 5.6 m, total 9.3 m.

## Gaps

Exact window counts/heights where nomination is silent are inferred and labelled in sculpt.py; judge should weigh footprint/identity notes above.

## Judge (2026-12-31, independent, agent 12a58003-bb72-4c4f-97bf-e39eb45559d5)

Scores massing/roof 4.0, openings/bays 3.5, features 3.5, materials 4.0, footprint fit 3.0; mean 3.60; verdict **PASS**. Largest discrepancy: 18 windows are evenly spaced all round, ignoring Section 7 distribution (10 south half / 8 north, covered windows by north door) and crowding the four doors; doors render near-black vs red vertical-board doors in photos. Full review + fixes in JUDGE.md.
