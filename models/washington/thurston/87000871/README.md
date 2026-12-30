---
nrhp_ref: '87000871'
nrhp_refs_all:
- '87000871'
name: American Legion Hall
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 219 W. Legion Way
gers_id: bf2c0fa4-6eaa-4efe-aeb0-dfdd3d9d875d
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.9034633
lat: 47.0427965
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000871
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

# 87000871 — American Legion Hall

219 W. Legion Way, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `bf2c0fa4-6eaa-4efe-aeb0-dfdd3d9d875d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9034633, 47.0427965].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

American Legion Hall square 2.5st brick flat E + vaulted W stucco front parapet pediment-gable brick bands/arch entry small square casements.

Footprint 36.4x36.3m, area 1179.2m2, rectangularity 0.89, u-axis -83.9deg.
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
