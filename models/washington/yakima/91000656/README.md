---
nrhp_ref: '91000656'
nrhp_refs_all:
- '91000656'
name: US Post Office--Sunnyside Main
state: washington
county: Yakima
county_slug: yakima
city: Sunnyside
address: 713 E. Edison Ave.
gers_id: 88ed6b9b-ebf0-4cc0-9c6c-41d8e02f63fc
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.0111433
lat: 46.3235313
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000656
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
index: models/washington/yakima/index.yaml
---

# 91000656 — US Post Office--Sunnyside Main

713 E. Edison Ave., Sunnyside, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `88ed6b9b-ebf0-4cc0-9c6c-41d8e02f63fc`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.0111433, 46.3235313].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Sunnyside PO 2st red brick flat 7 bays 5 central recessed piers.

Footprint 26.9x19.6m, area 427.5m2, rectangularity 0.81, u-axis -0.5deg.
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
