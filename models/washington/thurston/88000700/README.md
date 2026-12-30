---
nrhp_ref: '88000700'
nrhp_refs_all:
- '88000700'
name: Rice, L. N., House
state: washington
county: Thurston
county_slug: thurston
city: Yelm
address: 12247 Vail Rd., SE
gers_id: 29fa44fe-1687-4513-b1cb-7c382a67eba5
status: held
publishable: false
held_reason: Footprint oversize incl outbuildings; inset house.
lon: -122.5737258
lat: 46.9092813
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000700
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.06
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.8
  held_reason: Footprint oversize incl outbuildings; inset house.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint oversize incl outbuildings; inset house.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    oversize incl outbuildings; inset house.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 88000700 — Rice, L. N., House

12247 Vail Rd., SE, Yelm, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `29fa44fe-1687-4513-b1cb-7c382a67eba5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.5737258, 46.9092813].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Rice Foursquare 2st hip boxed cornice hip dormers front/rear 2 chimneys drop siding wrap porch E+N turned posts polygonal bays.

Footprint 33.3x19.0m, area 445.1m2, rectangularity 0.7, u-axis -1.2deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint oversize incl outbuildings; inset house.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint oversize incl outbuildings; inset house.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
