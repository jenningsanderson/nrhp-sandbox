---
nrhp_ref: '88000693'
nrhp_refs_all:
- '88000693'
name: Colvin House
state: washington
county: Thurston
county_slug: thurston
city: Tenino
address: 16828 Old Hwy. 99
gers_id: 39a25d0a-b277-445c-9b9d-4b1a456ec3b4
status: held
publishable: false
held_reason: Footprint rect0.57 long/merged farmstead; inset house.
lon: -122.8911644
lat: 46.8314782
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000693.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000693.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000693
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.06
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.8
  held_reason: Footprint rect0.57 long/merged farmstead; inset house.
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: Footprint rect0.57 long/merged farmstead; inset house.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    rect0.57 long/merged farmstead; inset house.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 88000693 — Colvin House

16828 Old Hwy. 99, Tenino, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `39a25d0a-b277-445c-9b9d-4b1a456ec3b4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8911644, 46.8314782].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Colvin 1.5st side-gable plank central cross gable rear L wing clapboard wrap porch W+S.

Footprint 15.2x41.8m, area 364.2m2, rectangularity 0.57, u-axis 89.9deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint rect0.57 long/merged farmstead; inset house.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint rect0.57 long/merged farmstead; inset house.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
