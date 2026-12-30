---
nrhp_ref: '85001110'
nrhp_refs_all:
- '85001110'
name: Morgan, O. L. and Josephine, House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1033 Pierce St.
gers_id: b947e98f-d8c2-4784-921c-3c9f4266ad30
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7682039
lat: 48.1173776
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001110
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

# 85001110 — Morgan, O. L. and Josephine, House

1033 Pierce St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `b947e98f-d8c2-4784-921c-3c9f4266ad30`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7682039, 48.1173776].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Morgan 2st hip central gabled dormer half-round window rectangular bays hip entry porch drop siding shop wing.

Footprint 19.6x8.3m, area 148.7m2, rectangularity 0.91, u-axis 30.0deg.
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
