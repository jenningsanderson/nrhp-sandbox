---
nrhp_ref: '87000063'
nrhp_refs_all:
- '87000063'
name: Card, Rupert, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 1105 W. A St.
gers_id: 4986d239-0f04-4904-8641-0f21bd6e10c5
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.52557
lat: 46.5995112
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000063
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

# 87000063 — Card, Rupert, House

1105 W. A St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `4986d239-0f04-4904-8641-0f21bd6e10c5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.52557, 46.5995112].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2.5st front-gable Craftsman/Tudor half-timber, clapboard/shingle/stucco, massive square porch columns + balcony above.

Footprint 13.5x12.3m, area 165.9m2, rectangularity 1.0, u-axis 0.1deg.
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
