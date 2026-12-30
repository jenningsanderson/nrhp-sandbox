---
nrhp_ref: '13000211'
nrhp_refs_all:
- '13000211'
name: Bumping Lake Resort
state: washington
county: Yakima
county_slug: yakima
city: Naches
address: 781 Bumping Lake Rd.
gers_id: a21a2a93-7fa1-4450-8d2e-75ea1a6ea023
status: held
publishable: false
held_reason: Footprint 48m2 far smaller than 2040sqft lodge; likely outbuilding polygon.
lon: -121.3004299
lat: 46.8744557
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000211
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.8
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 2.0
  held_reason: Footprint 48m2 far smaller than 2040sqft lodge; likely outbuilding
    polygon.
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: Footprint 48m2 far smaller than 2040sqft lodge; likely outbuilding
    polygon.
  gaps_count: 3
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Footprint 48m2 far smaller than 2040sqft lodge; likely outbuilding polygon.. Fix:
    No stage-5 change; stage-3 candidate passed/held as judged, shipped with quality
    noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 13000211 — Bumping Lake Resort

781 Bumping Lake Rd., Naches, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `a21a2a93-7fa1-4450-8d2e-75ea1a6ea023`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-121.3004299, 46.8744557].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Normandie Lodge resort main building, log/rustic, porch, stone chimney; matched building only of complex.

Footprint 8.1x6.5m, area 48.4m2, rectangularity 0.91, u-axis -1.5deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 48m2 far smaller than 2040sqft lodge; likely outbuilding polygon.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Footprint 48m2 far smaller than 2040sqft lodge; likely outbuilding polygon.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.0, mean 2.8
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
