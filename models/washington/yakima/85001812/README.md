---
nrhp_ref: '85001812'
nrhp_refs_all:
- '85001812'
name: Gilbert, H. M., House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 2109 W. Yakima Ave.
gers_id: f2955ebc-0a50-45be-8c2d-8a1ffc69efb8
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5376174
lat: 46.5974996
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001812
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 85001812 — Gilbert, H. M., House

2109 W. Yakima Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `f2955ebc-0a50-45be-8c2d-8a1ffc69efb8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5376174, 46.5974996].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2st Queen Anne cross-gables, polygonal turret SE porch, wrap veranda 3 sides, diamond shingles upper.

Footprint 23.1x17.2m, area 395.7m2, rectangularity 1.0, u-axis 4.1deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
