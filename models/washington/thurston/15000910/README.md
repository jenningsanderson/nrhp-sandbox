---
nrhp_ref: '15000910'
nrhp_refs_all:
- '15000910'
name: Stoecker, Richard & Lydia
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 1701 4th Ave., E.
gers_id: 32177acf-52d4-45e2-87ac-28d85f39443f
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.8788691
lat: 47.0458052
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000910
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 15000910 — Stoecker, Richard & Lydia

1701 4th Ave., E., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `32177acf-52d4-45e2-87ac-28d85f39443f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8788691, 47.0458052].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Stoecker 1.5st frame 1925 clapboard 34x30 cross gable jerkin-head clipped gables exposed purlins flared bargeboards rear dormer.

Footprint 16.1x12.8m, area 166.4m2, rectangularity 0.81, u-axis 89.2deg.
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

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
