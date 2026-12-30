---
nrhp_ref: '85002662'
nrhp_refs_all:
- '85002662'
name: Pettygrove, Benjamin S., House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1000 G St.
gers_id: b23cfa22-0795-48ff-b747-2356bfb54a28
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7730511
lat: 48.1222298
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002662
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
index: models/washington/jefferson/index.yaml
---

# 85002662 — Pettygrove, Benjamin S., House

1000 G St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `b23cfa22-0795-48ff-b747-2356bfb54a28`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7730511, 48.1222298].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Pettygrove 2.5st cross-gable squat square tower steep pyramidal+finial shingle upper half-round fan gable wrap porch.

Footprint 20.7x12.8m, area 217.7m2, rectangularity 0.82, u-axis 79.7deg.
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
