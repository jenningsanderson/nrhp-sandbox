---
nrhp_ref: '77001364'
nrhp_refs_all:
- '77001364'
name: Morse, Robert I., House
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 1014 N. Garden St.
gers_id: c7dbbec1-5755-4717-97f8-982b05fefe08
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4783679
lat: 48.7444002
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001364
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
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 77001364 — Morse, Robert I., House

1014 N. Garden St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `c7dbbec1-5755-4717-97f8-982b05fefe08`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4783679, 48.7444002].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Morse House 2.5st frame Colonial/Classical stone foundation raised porch curved stair.

Footprint 16.3x14.3m, area 232.0m2, rectangularity 0.99, u-axis -45.5deg.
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
