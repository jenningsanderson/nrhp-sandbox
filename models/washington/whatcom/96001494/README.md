---
nrhp_ref: '96001494'
nrhp_refs_all:
- '96001494'
name: Washington Grocery Company Warehouse
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 1125 Railroad Ave.
gers_id: fbdd53de-efa5-48ec-baaa-18ad7a5689df
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4802082
lat: 48.7480661
eave_height_m: 12.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001494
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
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 96001494 — Washington Grocery Company Warehouse

1125 Railroad Ave., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `fbdd53de-efa5-48ec-baaa-18ad7a5689df`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4802082, 48.7480661].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Washington Grocery Warehouse 3st concrete dentilled metal cornice industrial regular bays.

Footprint 33.5x30.4m, area 1010.9m2, rectangularity 0.99, u-axis 44.7deg.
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
