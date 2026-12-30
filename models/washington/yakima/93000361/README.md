---
nrhp_ref: '93000361'
nrhp_refs_all:
- '93000361'
name: Young Women's Christian Association Building
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 15 N. Naches Ave.
gers_id: 3f59d539-8319-4652-b9db-7b2b2d922015
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.4999857
lat: 46.6047979
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000361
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
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Arched porch
    arcade not readable. Fix: Added porch arcade massing'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 93000361 — Young Women's Christian Association Building

15 N. Naches Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `3f59d539-8319-4652-b9db-7b2b2d922015`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.4999857, 46.6047979].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

YWCA Georgian Revival brick 2st central + gabled pavilions 85ft W facade porch arcade 1st N wing gym arched panels.

Footprint 41.2x26.7m, area 782.6m2, rectangularity 0.71, u-axis 17.9deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Arched porch arcade not readable
5. Fix loop + re-judge — Added porch arcade massing

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
