---
nrhp_ref: '96000051'
nrhp_refs_all:
- '96000051'
name: Masonic Temple
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 321 E. Yakima Ave.
gers_id: 8ebc05aa-f2ae-4722-aae3-1bbda9fb5088
status: held
publishable: false
held_reason: Footprint 22796m2 city-block merged; inset tower only.
lon: -120.5021094
lat: 46.6038349
eave_height_m: 30.0
total_height_m: 31.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000051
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
  held_reason: Footprint 22796m2 city-block merged; inset tower only.
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 22796m2 city-block merged; inset tower only.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Mansard cap
    + pilasters missing vs photo; merged footprint. Fix: Added mansard cap seen in
    photo'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 96000051 — Masonic Temple

321 E. Yakima Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `8ebc05aa-f2ae-4722-aae3-1bbda9fb5088`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5021094, 46.6038349].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Masonic Temple 8st 50x130ft regular office fenestration parapet.

Footprint 214.6x122.6m, area 22795.6m2, rectangularity 0.87, u-axis 17.8deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Mansard cap + pilasters missing vs photo; merged footprint
5. Fix loop + re-judge — Added mansard cap seen in photo

## Gaps / inferred

- Footprint 22796m2 city-block merged; inset tower only.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.2, mean 2.74
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
