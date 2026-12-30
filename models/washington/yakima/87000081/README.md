---
nrhp_ref: '87000081'
nrhp_refs_all:
- '87000081'
name: Moore, Edward B., House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 222 N. Second St.
gers_id: 243c92bf-3136-4316-9067-abbda6e82c7f
status: held
publishable: false
held_reason: Footprint 19642m2 merged city-block; inset house.
lon: -120.507505
lat: 46.5975202
eave_height_m: 7.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000081
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.74
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 1.2
  held_reason: Footprint 19642m2 merged city-block; inset house.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 19642m2 merged city-block; inset house.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    19642m2 merged city-block; inset house.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000081 — Moore, Edward B., House

222 N. Second St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `243c92bf-3136-4316-9067-abbda6e82c7f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.507505, 46.5975202].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Moore Colonial Revival 2.5st classical portico/dormers.

Footprint 243.8x122.8m, area 19641.7m2, rectangularity 0.66, u-axis -71.0deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 19642m2 merged city-block; inset house.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 19642m2 merged city-block; inset house.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.2, mean 2.74
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
