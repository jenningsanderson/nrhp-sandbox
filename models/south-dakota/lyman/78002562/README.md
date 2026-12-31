---
nrhp_ref: '78002562'
name: Vernon, Edgar, House
state: south_dakota
county: Lyman
city: Presho
address: Off U.S. 16
gers_id: d64cb54a-71e8-4293-a01c-4e2cac20993c
status: held
held_reason: 692m2 oversize/merged outline; identity/anchor unverified (stage-5 compact rebuild)
footprint_problem: oversize
lon: -100.05135547500001
lat: 43.908092499999995
eave_height_m: 4.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002562
sculpt: sculpt.py
anchor:
  lon: -100.05135547500001
  lat: 43.908092499999995
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json)
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000044b813364d0359c095b2b1b739f445403cfa5fae450359c0364e548039f445401264a99a450359c0988b53083ff44540e481c8224d0359c0f7efb03f3ff4454044b813364d0359c095b2b1b739f44540
  bbox: [-100.0515876, 43.9080048, -100.0511233, 43.9081802]
quality:
  verdict: HELD
  score: 3.20
  footprint_fit: 2.0
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: 692m2 oversize/merged outline; identity/anchor unverified (stage-5 compact rebuild)
  review_status: independent re-judge 81a3f36f-e636-4b00-9e32-1efbeb6546a0 2026-12-31 (stage 5, see JUDGE.md)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 78002562 - Vernon, Edgar, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 5 beside itself; `rounds/stage-1..3.gltf` + `rounds/stage-5.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth -45) and visually compared with nomination photos/description. No generic generator, no photo textures. Status: **held** (HELD, mean 3.20, independent re-judge 2026-12-31 stage 5, see JUDGE.md), publishable false.

## Evidence

Section 7 (Description) + photos viewed (white 1.5-story Victorian, irregular gable/hip roof, polygonal entry with multisided roof, oriel, dormers, brick chimney). East facade oriel + polygonal entry, other sides plain flat-top double-hung with slip sills, eyebrow window west. Built 1908. Top candidate is 37x19 m rectangle, far oversize for the house; house modelled in eastern portion nearest NRHP point, anchor unverified. Judge to weigh identity. No Mapillary used.

Match: candidate GERS `d64cb54a-71e8-4293-a01c-4e2cac20993c` v4, score 26.4, distance 13.6 m, area 692.4 m2, Overture height 4.650807857513428. Anchor is footprint ring vertex-mean (closing vertex excluded), never the NRHP point. NPS PDFs cache-first in shared south-dakota-2026-12-31/nps-cache.

## Stages

1 Massing/footprint lock. 2 Openings/features per Section 7/photos. 3 Materials/refinement (candidate judged). Heights photo/nomination-estimated: eave 4.4 m, total 8.2 m.

## Gaps

Exact window counts/heights where nomination is silent are inferred and labelled in sculpt.py; judge should weigh footprint/identity notes above.

## Judge (2026-12-31, independent, agent 12a58003-bb72-4c4f-97bf-e39eb45559d5)

Scores massing/roof 2.5, openings/bays 3.0, features 2.5, materials 3.5, footprint fit 2.0; mean 2.70; verdict **HELD**. Largest discrepancy: Footprint/identity: 37x19m/692m2 outline is far larger than the 1.5-story house; model is an elongated ~20x12m block with invented west wing, not the compact irregular Victorian in photos. East polygonal entry/oriel are displaced (oriel on NE flank, entry door not in polygonal entry, squashed cone entry roof). Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31, fix agent — not judge)

House rebuilt compact in the eastern portion of the oversize outline (9x10 m main block + smaller west wing; elongated invented west wing removed — identity/anchor still unverified, no rematch claimed). East facade rebuilt from photos: polygonal entry with door in its flat east face, angled entry windows and steep multisided (hexagonal) entry roof; rectangular oriel on the east face with side lights and hip cap; varied dormer/window sizes; eyebrow window widened and legible in the west gable; siding/foundation bands clipped to main block and wing only, entry band sticks removed. Regression/detail: render az -45/0/135 checked, no stray bands, chimney retained.

Clean final `sculpt.py` (no stage parameter) builds stage 5: `candidate.gltf` sha256 `c6d0bfb2c0d200672e5c3dc88fe324a603ad6d49a6768c693c48550785368400` = `rounds/stage-5.gltf` (hash-verified). `render.png` re-rendered and viewed. Quality scores above are the stage-5 independent re-judge scores (mean 3.20, HELD); stage-3 mean was 2.70. No index edits in this round.
