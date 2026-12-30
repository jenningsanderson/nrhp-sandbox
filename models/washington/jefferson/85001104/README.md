---
nrhp_ref: '85001104'
nrhp_refs_all:
- '85001104'
name: Harper, F. C., House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 502 Reed St.
gers_id: 038fe27d-46b2-4886-a677-47d4339906d6
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.76258
lat: 48.1261008
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001104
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
index: models/washington/jefferson/index.yaml
---

# 85001104 — Harper, F. C., House

502 Reed St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `038fe27d-46b2-4886-a677-47d4339906d6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.76258, 48.1261008].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Harper 2st hip+3 gables 2st polygonal bays hooded wrap porch SW.

Footprint 17.1x10.7m, area 177.9m2, rectangularity 0.97, u-axis -57.5deg.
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
