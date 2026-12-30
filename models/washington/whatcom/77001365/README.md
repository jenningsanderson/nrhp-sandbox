---
nrhp_ref: '77001365'
nrhp_refs_all:
- '77001365'
name: Old Main, Western Washington State College
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 516 High St.
gers_id: 149fedfb-93bc-4140-a554-79f3ab454549
status: held
publishable: false
held_reason: Footprint 3989m2 rect0.53 campus complex; inset main block.
lon: -122.48402
lat: 48.7380186
eave_height_m: 12.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001365
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.94
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.2
  held_reason: Footprint 3989m2 rect0.53 campus complex; inset main block.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 3989m2 rect0.53 campus complex; inset main block.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    3989m2 rect0.53 campus complex; inset main block.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 77001365 — Old Main, Western Washington State College

516 High St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `149fedfb-93bc-4140-a554-79f3ab454549`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.48402, 48.7380186].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Old Main brick/sandstone hip roofs round-arch upper windows; complex/campus matched building.

Footprint 136.9x55.0m, area 3988.7m2, rectangularity 0.53, u-axis 45.4deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 3989m2 rect0.53 campus complex; inset main block.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 3989m2 rect0.53 campus complex; inset main block.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.2, mean 2.94
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
