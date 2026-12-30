---
nrhp_ref: '87000083'
nrhp_refs_all:
- '87000083'
name: Perrin, Winfield, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 12 S. Eleventh Ave.
gers_id: 3eeedf57-e5f1-461a-8402-8a48aeeb891c
status: held
publishable: false
held_reason: Footprint only 34m2 far smaller than 2st duplex.
lon: -120.5504727
lat: 46.5977312
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000083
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
  held_reason: Footprint only 34m2 far smaller than 2st duplex.
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: Footprint only 34m2 far smaller than 2st duplex.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    only 34m2 far smaller than 2st duplex.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000083 — Perrin, Winfield, House

12 S. Eleventh Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `3eeedf57-e5f1-461a-8402-8a48aeeb891c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5504727, 46.5977312].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Perrin 2st stucco Neo-Classical portico stepped gable parapets end chimneys.

Footprint 7.0x4.9m, area 34.5m2, rectangularity 1.0, u-axis -89.9deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint only 34m2 far smaller than 2st duplex.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint only 34m2 far smaller than 2st duplex.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
