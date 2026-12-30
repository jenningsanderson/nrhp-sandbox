---
nrhp_ref: '79002568'
nrhp_refs_all:
- '79002568'
name: U. S. Post Office and Courthouse
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 25 S. 3rd St
gers_id: 32b67746-2d42-4ae5-b791-77ca3d7908e9
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.502146
lat: 46.602033
eave_height_m: 12.4
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002568.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002568.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002568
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 79002568 — U. S. Post Office and Courthouse

25 S. 3rd St, Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `32b67746-2d42-4ae5-b791-77ca3d7908e9`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.502146, 46.602033].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

US Post Office/Courthouse Yakima 3st limestone Renaissance Revival flat roof rusticated ground 118x72ft + E wings.

Footprint 37.6x36.4m, area 1350.8m2, rectangularity 0.99, u-axis 18.3deg.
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
