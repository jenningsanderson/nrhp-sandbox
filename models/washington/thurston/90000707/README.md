---
nrhp_ref: '90000707'
nrhp_refs_all:
- '90000707'
name: Lackamas School
state: washington
county: Thurston
county_slug: thurston
city: Yelm
address: 16240, 16312 Bald Hill Rd. SE.
gers_id: 378cd079-2fde-4fe1-a18b-9537cd8c0b76
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.486959
lat: 46.850907
eave_height_m: 4.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000707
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
index: models/washington/thurston/index.yaml
---

# 90000707 — Lackamas School

16240, 16312 Bald Hill Rd. SE., Yelm, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `378cd079-2fde-4fe1-a18b-9537cd8c0b76`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.486959, 46.850907].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Lackamas School square Craftsman 1st+basement four-gable exposed rafters open belfry center clapboard columned porch sign; gym/teacherage separate.

Footprint 21.9x21.5m, area 433.7m2, rectangularity 0.92, u-axis -20.5deg.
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
