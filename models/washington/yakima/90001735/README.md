---
nrhp_ref: '90001735'
nrhp_refs_all:
- '90001735'
name: Buckeye Ranch House
state: washington
county: Yakima
county_slug: yakima
city: Naches
address: 10881 WA 410
gers_id: 0ed1459a-3181-4040-a6af-51ca618f43e9
status: held
publishable: false
held_reason: Low match score; footprint larger than 30x30ft house+veranda.
lon: -120.8897728
lat: 46.7986136
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001735
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: Low match score; footprint larger than 30x30ft house+veranda.
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: Low match score; footprint larger than 30x30ft house+veranda.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Low match
    score; footprint larger than 30x30ft house+veranda.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 90001735 — Buckeye Ranch House

10881 WA 410, Naches, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `0ed1459a-3181-4040-a6af-51ca618f43e9`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.8897728, 46.7986136].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2st concrete-block L-plan cross-gables, red metal pantile roof, 2-tier wrap veranda, rock-faced/polished block quoins, 2 chimneys, rounded west bay.

Footprint 13.5x11.3m, area 126.7m2, rectangularity 0.83, u-axis -1.6deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Low match score; footprint larger than 30x30ft house+veranda.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Low match score; footprint larger than 30x30ft house+veranda.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
