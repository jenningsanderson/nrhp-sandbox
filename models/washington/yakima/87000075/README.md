---
nrhp_ref: '87000075'
nrhp_refs_all:
- '87000075'
name: Lindsey, William, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 301 N. Eighth St.
gers_id: e3a5b799-aa2a-4a08-97df-8d784251bd3c
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.497108
lat: 46.608714
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000075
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

# 87000075 — Lindsey, William, House

301 N. Eighth St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `e3a5b799-aa2a-4a08-97df-8d784251bd3c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.497108, 46.608714].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2st Stick/Queen Anne intersecting gables 2-level open porch turned posts squared bay.

Footprint 16.3x8.4m, area 135.8m2, rectangularity 0.99, u-axis 18.6deg.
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
