---
nrhp_ref: '99000403'
nrhp_refs_all:
- '99000403'
name: Oakland Block
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 310-318 W. Holly St. and 419 Champion St.
gers_id: ea9fe4b5-dc23-4740-b58b-06db8d49120c
status: held
publishable: false
held_reason: Footprint rect0.57 irregular; inset.
lon: -122.4817119
lat: 48.7517329
eave_height_m: 10.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000403
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.02
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.6
  held_reason: Footprint rect0.57 irregular; inset.
  iterations: 4
  confidence: high
  provisional: true
  footprint_mismatch: Footprint rect0.57 irregular; inset.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    rect0.57 irregular; inset.. Fix: No stage-5 change; stage-3 candidate passed/held
    as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 99000403 — Oakland Block

310-318 W. Holly St. and 419 Champion St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `ea9fe4b5-dc23-4740-b58b-06db8d49120c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4817119, 48.7517329].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Oakland Block Late Victorian storefront bays piers rect windows.

Footprint 36.1x37.8m, area 775.3m2, rectangularity 0.57, u-axis 46.4deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint rect0.57 irregular; inset.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint rect0.57 irregular; inset.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
