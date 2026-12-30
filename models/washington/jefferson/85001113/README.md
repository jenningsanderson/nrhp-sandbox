---
nrhp_ref: '85001113'
nrhp_refs_all:
- '85001113'
name: Ralston, Judge, House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1523 Madison St.
gers_id: 95e9e772-5d4f-4086-994c-dcb011969c84
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.76208
lat: 48.1240746
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001113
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

# 85001113 — Ralston, Judge, House

1523 Madison St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `95e9e772-5d4f-4086-994c-dcb011969c84`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.76208, 48.1240746].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Ralston 2st hip 2st bay S gable enclosed entry porch pedimented drop siding.

Footprint 26.9x18.3m, area 282.9m2, rectangularity 0.57, u-axis 31.6deg.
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
