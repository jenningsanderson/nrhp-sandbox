---
nrhp_ref: '90001074'
nrhp_refs_all:
- '90001074'
name: Rosedell
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 1811 W. Yakima Ave.
gers_id: 27c8716d-f2e0-480d-8414-46d78273f45a
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.533591
lat: 46.5973846
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001074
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

# 90001074 — Rosedell

1811 W. Yakima Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `27c8716d-f2e0-480d-8414-46d78273f45a`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.533591, 46.5973846].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Rosedell rusticated ashlar cross-gable 2.5st circular tower SE two 2st porticos fluted columns pediments urn finials.

Footprint 21.1x16.2m, area 267.1m2, rectangularity 0.78, u-axis 90.0deg.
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
