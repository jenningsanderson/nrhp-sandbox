---
nrhp_ref: '87000091'
nrhp_refs_all:
- '87000091'
name: Watt, William, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 1511 W. Chestnut Ave.
gers_id: 11beffcb-42f3-4902-9a3d-6f6aa41697b0
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5300934
lat: 46.5964647
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000091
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
index: models/washington/yakima/index.yaml
---

# 87000091 — Watt, William, House

1511 W. Chestnut Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `11beffcb-42f3-4902-9a3d-6f6aa41697b0`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5300934, 46.5964647].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Watt Foursquare/Craftsman 2st hip flared gabled dormers flat porch Tuscan lava stone.

Footprint 13.9x12.6m, area 175.6m2, rectangularity 1.0, u-axis 0.2deg.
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
