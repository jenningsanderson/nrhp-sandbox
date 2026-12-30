---
nrhp_ref: '85001102'
nrhp_refs_all:
- '85001102'
name: Fitzgerald, Thomas, House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 832 T St.
gers_id: e0e79ac2-06cd-44c8-ba47-ebe6530874c8
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7692106
lat: 48.1303902
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001102.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001102.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001102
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 85001102 — Fitzgerald, Thomas, House

832 T St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `e0e79ac2-06cd-44c8-ba47-ebe6530874c8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7692106, 48.1303902].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Fitzgerald 2st gable wood shingle flared eave corner porch SW drop siding fancy shingle gable.

Footprint 12.8x9.2m, area 104.3m2, rectangularity 0.88, u-axis -12.2deg.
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
