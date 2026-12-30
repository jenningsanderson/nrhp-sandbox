---
nrhp_ref: '90001075'
nrhp_refs_all:
- '90001075'
name: Delphi School
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 7601 SW. Delphi Rd.
gers_id: 120e8a5f-3d38-4b53-b76c-a7d95a09ee64
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -123.0198345
lat: 46.9793011
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001075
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
index: models/washington/thurston/index.yaml
---

# 90001075 — Delphi School

7601 SW. Delphi Rd., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `120e8a5f-3d38-4b53-b76c-a7d95a09ee64`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.0198345, 46.9793011].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Delphi School 1st rectangular gable composition open eaves exposed rafters drop siding hip vestibule SE full-width east porch turned posts sign.

Footprint 17.6x11.5m, area 201.0m2, rectangularity 0.99, u-axis -5.1deg.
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
