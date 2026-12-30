---
nrhp_ref: '76001925'
nrhp_refs_all:
- '76001925'
name: St. Joseph's Mission
state: washington
county: Yakima
county_slug: yakima
city: Tampico
address: E of Tampico on Tampico Rd.
gers_id: ab4d4747-1ba2-442a-94dd-7a930ee24baf
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.14); shipped with quality noted
lon: -120.759676
lat: 46.5315468
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001925
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.14
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.2
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 76001925 — St. Joseph's Mission

E of Tampico on Tampico Rd., Tampico, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `ab4d4747-1ba2-442a-94dd-7a930ee24baf`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.759676, 46.5315468].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

St Joseph Mission 1st log cruciform chapel dovetail gable shake board-batten gables iron cross E gable doors both ends.

Footprint 6.9x6.4m, area 40.5m2, rectangularity 0.91, u-axis -87.7deg.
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

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.2, mean 3.14
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
