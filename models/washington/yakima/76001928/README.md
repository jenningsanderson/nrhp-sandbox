---
nrhp_ref: '76001928'
nrhp_refs_all:
- '76001928'
name: Donald House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 304 N. 2nd St.
gers_id: fe9dfb2e-b22b-44b9-b58e-b4cfe528fce2
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5070008
lat: 46.6065758
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001928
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 76001928 — Donald House

304 N. 2nd St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `fe9dfb2e-b22b-44b9-b58e-b4cfe528fce2`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5070008, 46.6065758].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2.5st stone 1st/shingle 2nd Prairie/bungalow, shed dormers, broad wrap verandah.

Footprint 29.0x21.9m, area 529.2m2, rectangularity 0.83, u-axis -71.2deg.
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
