---
nrhp_ref: '77001366'
nrhp_refs_all:
- '77001366'
name: Roeder, Victor A., House
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 2600 Sunset Dr.
gers_id: 8e5d9d42-c2c7-4e36-95e7-5c698d5cda65
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4791686
lat: 48.766069
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001366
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
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 77001366 — Roeder, Victor A., House

2600 Sunset Dr., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `8e5d9d42-c2c7-4e36-95e7-5c698d5cda65`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4791686, 48.766069].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Roeder 2st brick 1st/pebble stucco upper gable broad eaves triangle brackets sandstone chimney tripartite windows balcony.

Footprint 21.3x19.5m, area 318.8m2, rectangularity 0.77, u-axis -62.5deg.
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
