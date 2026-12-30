---
nrhp_ref: '87000092'
nrhp_refs_all:
- '87000092'
name: West, Dr. Edmond, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 202 S. Sixteenth Ave.
gers_id: ddf415ee-a41e-4981-a2d1-d44f4258fa5a
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5307444
lat: 46.5960662
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000092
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

# 87000092 — West, Dr. Edmond, House

202 S. Sixteenth Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `ddf415ee-a41e-4981-a2d1-d44f4258fa5a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5307444, 46.5960662].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

West Neo-Colonial 2st hip eyebrow dormer full porch Tuscan enclosed upper porch.

Footprint 16.5x12.5m, area 206.7m2, rectangularity 1.0, u-axis -89.8deg.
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
