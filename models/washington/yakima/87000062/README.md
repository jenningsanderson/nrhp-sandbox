---
nrhp_ref: '87000062'
nrhp_refs_all:
- '87000062'
name: Howay--Dykstra House
state: washington
county: Yakima
county_slug: yakima
city: Grandview
address: 114 Birch St.
gers_id: 0644149f-0d14-483b-b6bd-974a2a2fb059
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -119.8993364
lat: 46.2550162
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000062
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

# 87000062 — Howay--Dykstra House

114 Birch St., Grandview, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `0644149f-0d14-483b-b6bd-974a2a2fb059`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.8993364, 46.2550162].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2st Arts&Crafts cross-gable low pitch exposed rafters tile/stucco/brick recessed porch stepped chimney.

Footprint 15.8x13.6m, area 215.0m2, rectangularity 1.0, u-axis 0.4deg.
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
