---
nrhp_ref: '11000150'
nrhp_refs_all:
- '11000150'
name: Young, Fred and Elizabeth, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 804 S 22nd Ave
gers_id: 071e8a15-8b3e-4716-8764-683cdcad0219
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.0); shipped with quality noted
lon: -120.5385617
lat: 46.5894101
eave_height_m: 4.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000150
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.0
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 3.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 11000150 — Young, Fred and Elizabeth, House

804 S 22nd Ave, Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `071e8a15-8b3e-4716-8764-683cdcad0219`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5385617, 46.5894101].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Young 1st+daylight basement Mid-century shallow gable + butterfly shed wing deep eaves Roman brick/vertical boards 2 large chimneys.

Footprint 28.3x20.0m, area 565.2m2, rectangularity 1.0, u-axis 0.0deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.0, mean 3.0
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
