---
nrhp_ref: '87000059'
nrhp_refs_all:
- '87000059'
name: Greene, James, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 203 N. Ninth St.
gers_id: fe98c679-2294-4184-b2d5-7336f0da69e6
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.14); shipped with quality noted
lon: -120.494941
lat: 46.6087685
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000059
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.14
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.2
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
index: models/washington/yakima/index.yaml
---

# 87000059 — Greene, James, House

203 N. Ninth St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `fe98c679-2294-4184-b2d5-7336f0da69e6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.494941, 46.6087685].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

1.5st Queen Anne intersecting gables octagonal turret SW fish-scale shingles entry+side porches turned posts.

Footprint 8.0x7.1m, area 57.3m2, rectangularity 1.0, u-axis 18.6deg.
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

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.2, mean 3.14
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
