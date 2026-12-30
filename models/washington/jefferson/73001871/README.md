---
nrhp_ref: '73001871'
nrhp_refs_all:
- '73001871'
name: Jefferson County Courthouse
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: Jefferson and Case Sts.
gers_id: 0f45f8d1-a932-49ce-be2f-783edd6ef879
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7677197
lat: 48.1121156
eave_height_m: 11.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001871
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
  iterations: 5
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Clock tower
    too thin/chimney-like vs photo. Fix: Widened clock tower + spire'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 73001871 — Jefferson County Courthouse

Jefferson and Case Sts., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `0f45f8d1-a932-49ce-be2f-783edd6ef879`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7677197, 48.1121156].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Jefferson County Courthouse clock tower 143ft red brick/grey stone Romanesque main 3st.

Footprint 26.5x46.5m, area 977.0m2, rectangularity 0.79, u-axis -57.7deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Clock tower too thin/chimney-like vs photo
5. Fix loop + re-judge — Widened clock tower + spire

## Gaps / inferred

- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0, mean 3.4
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
