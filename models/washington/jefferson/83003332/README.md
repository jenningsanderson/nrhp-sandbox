---
nrhp_ref: '83003332'
nrhp_refs_all:
- '83003332'
name: Saint's Rest, Tukey's Pioneer Cabin and Homestead House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: Chevy Chase Rd.
gers_id: 39492584-7d1f-4e8d-8bdb-c94969610ae3
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.1); shipped with quality noted
lon: -122.8436068
lat: 48.0527559
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003332
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.0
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

# 83003332 — Saint's Rest, Tukey's Pioneer Cabin and Homestead House

Chevy Chase Rd., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `39492584-7d1f-4e8d-8bdb-c94969610ae3`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8436068, 48.0527559].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Saint's Rest complex main Italianate house 2st bays truncated hip widow's walk brackets; cabin/homestead other resources.

Footprint 17.1x25.3m, area 373.4m2, rectangularity 0.86, u-axis 62.6deg.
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

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
