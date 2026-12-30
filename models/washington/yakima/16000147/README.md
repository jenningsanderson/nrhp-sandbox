---
nrhp_ref: '16000147'
nrhp_refs_all:
- '16000147'
name: First Baptist Church
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 515 East Yakima Ave.
gers_id: d8ad6d82-f59f-452d-84bf-6401fc2af72e
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -120.4989324
lat: 46.604168
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000147
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 16000147 — First Baptist Church

515 East Yakima Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `d8ad6d82-f59f-452d-84bf-6401fc2af72e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.4989324, 46.604168].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

First Baptist stone (basalt/granite/sandstone), hip+gable, SE+E towers crenellated flat, red tile-look roof, round-arch entries.

Footprint 40.9x26.7m, area 853.5m2, rectangularity 0.78, u-axis 18.7deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
