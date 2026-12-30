---
nrhp_ref: '74001982'
nrhp_refs_all:
- '74001982'
name: Tenino Depot
state: washington
county: Thurston
county_slug: thurston
city: Tenino
address: Off WA 507
gers_id: eac6b020-7bdd-4637-8e4b-c3f81890e339
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.8603969
lat: 46.8530214
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001982.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001982.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001982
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

# 74001982 — Tenino Depot

Off WA 507, Tenino, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `eac6b020-7bdd-4637-8e4b-c3f81890e339`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8603969, 46.8530214].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Tenino Depot 1st 40x80ft native gray sandstone rectangle agent bay track facade gabled hip bellcast wide eaves exposed rafters 2 sandstone chimneys.

Footprint 29.2x22.0m, area 467.2m2, rectangularity 0.73, u-axis 90.0deg.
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
