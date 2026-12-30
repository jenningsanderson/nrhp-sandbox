---
nrhp_ref: '84003647'
nrhp_refs_all:
- '84003647'
name: Larson, A. E., Building
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 6 S. 2nd St.
gers_id: 7ae8dad0-0d4e-452f-81ce-8caa68e0f6d5
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5049814
lat: 46.6021599
eave_height_m: 40.0
total_height_m: 43.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003647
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
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 84003647 — Larson, A. E., Building

6 S. 2nd St., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `7ae8dad0-0d4e-452f-81ce-8caa68e0f6d5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5049814, 46.6021599].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Larson Building 11st 65x130ft 188ft to flagpole salmon brick Art Deco setbacks.

Footprint 39.5x22.6m, area 891.5m2, rectangularity 1.0, u-axis -71.1deg.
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
