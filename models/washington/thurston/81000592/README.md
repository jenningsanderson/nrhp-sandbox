---
nrhp_ref: '81000592'
nrhp_refs_all:
- '81000592'
name: Thurston County Courthouse
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: Capitol Way
gers_id: 4cc1c09c-af86-4657-8107-0243b12ca530
status: held
publishable: false
held_reason: Low match score 34.5; identity from form/photo.
lon: -122.9001739
lat: 47.0376342
eave_height_m: 14.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000592
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: Low match score 34.5; identity from form/photo.
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: Low match score 34.5; identity from form/photo.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Low match
    score 34.5; identity from form/photo.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 81000592 — Thurston County Courthouse

Capitol Way, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `4cc1c09c-af86-4657-8107-0243b12ca530`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9001739, 47.0376342].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Thurston Courthouse H-plan raised basement 4st central rectangular tower 2st wings 184x84ft concrete sandstone facing set-back Art Deco pilasters eagle sculptures.

Footprint 55.3x28.5m, area 1173.1m2, rectangularity 0.75, u-axis 89.4deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Low match score 34.5; identity from form/photo.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Low match score 34.5; identity from form/photo.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
