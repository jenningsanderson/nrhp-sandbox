---
nrhp_ref: '85001108'
nrhp_refs_all:
- '85001108'
name: Lake-Little House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1607 Sheridan St.
gers_id: 013607cb-e31a-4aa9-898c-17d4e4c3177e
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7908419
lat: 48.1116658
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001108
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
index: models/washington/jefferson/index.yaml
---

# 85001108 — Lake-Little House

1607 Sheridan St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `013607cb-e31a-4aa9-898c-17d4e4c3177e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7908419, 48.1116658].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Lake-Little 1.5st T-gable full facade shed porch + central 2nd porch quatrefoil railings drop siding.

Footprint 9.9x13.5m, area 121.9m2, rectangularity 0.91, u-axis -89.7deg.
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
