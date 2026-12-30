---
nrhp_ref: '91000658'
nrhp_refs_all:
- '91000658'
name: US Post Office--Toppenish Main
state: washington
county: Yakima
county_slug: yakima
city: Toppenish
address: 14 Jefferson Ave.
gers_id: a528932f-84e0-43d7-9dce-337dc665c018
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.3119876
lat: 46.3756681
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000658.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000658.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000658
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

# 91000658 — US Post Office--Toppenish Main

14 Jefferson Ave., Toppenish, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `a528932f-84e0-43d7-9dce-337dc665c018`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.3119876, 46.3756681].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Toppenish PO 1st red brick 5 bays copper hip front/flat rear.

Footprint 40.6x18.6m, area 533.8m2, rectangularity 0.71, u-axis 46.5deg.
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
