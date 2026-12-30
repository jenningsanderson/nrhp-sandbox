---
nrhp_ref: '87000073'
nrhp_refs_all:
- '87000073'
- '87000087'
name: Larson--Hellieson House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 208 N. Naches Ave.
gers_id: 8e9948bf-d2b6-4747-a536-7cbde1bd87be
status: held
publishable: false
held_reason: Footprint 1239m2 merged; inset house. Shared-GERS refs.
lon: -120.5028958
lat: 46.6082393
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000073
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.9
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.0
  held_reason: Footprint 1239m2 merged; inset house. Shared-GERS refs.
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: Footprint 1239m2 merged; inset house. Shared-GERS refs.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    1239m2 merged; inset house. Shared-GERS refs.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000073 — Larson--Hellieson House

208 N. Naches Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `8e9948bf-d2b6-4747-a536-7cbde1bd87be`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5028958, 46.6082393].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Queen Anne intersecting gables pyramidal stair tower NE front porch Ionic columns. Shared GERS 87000073+87000087.

Footprint 52.6x37.8m, area 1239.2m2, rectangularity 0.62, u-axis -71.2deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 1239m2 merged; inset house. Shared-GERS refs.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 1239m2 merged; inset house. Shared-GERS refs.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.0, mean 2.9
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
