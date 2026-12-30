---
nrhp_ref: '90001248'
nrhp_refs_all:
- '90001248'
name: Nisqually School
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 341 Nisqually Cut-Off Rd. SE
gers_id: bdad14d5-a129-48f7-851f-d9308a83bedc
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7110715
lat: 47.0615969
eave_height_m: 4.0
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001248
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
index: models/washington/thurston/index.yaml
---

# 90001248 — Nisqually School

341 Nisqually Cut-Off Rd. SE, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `bdad14d5-a129-48f7-851f-d9308a83bedc`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7110715, 47.0615969].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Nisqually School 1st hip composition 2 brick chimneys drop siding east vestibule pedimental gable square open belfry pyramidal flagpole sign.

Footprint 17.5x22.0m, area 307.2m2, rectangularity 0.8, u-axis -3.9deg.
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
