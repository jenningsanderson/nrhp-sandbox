---
nrhp_ref: '88000690'
nrhp_refs_all:
- '88000690'
name: Elks Building
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 607--613 S. Capitol Way
gers_id: 10f066de-2ac3-4c95-bea9-31298b744376
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.9018315
lat: 47.0425248
eave_height_m: 11.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000690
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

# 88000690 — Elks Building

607--613 S. Capitol Way, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `10f066de-2ac3-4c95-bea9-31298b744376`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9018315, 47.0425248].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Elks Building brick 1919 Wohleb Craftsman detail Chicago/Commercial (S7 OCR form; photo-judged). Overture floors8 rejected vs h10.

Footprint 41.4x43.2m, area 1244.3m2, rectangularity 0.7, u-axis -84.7deg.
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
