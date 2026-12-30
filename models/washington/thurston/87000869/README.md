---
nrhp_ref: '87000869'
nrhp_refs_all:
- '87000869'
name: Olympia National Bank
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 422 S. Capitol Way
gers_id: b9686dec-1bc6-4395-bd81-31618a8a406c
status: held
publishable: false
held_reason: Footprint 2263m2 oversize/merged; inset bank block.
lon: -122.900938
lat: 47.044395
eave_height_m: 9.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000869
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.02
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.6
  held_reason: Footprint 2263m2 oversize/merged; inset bank block.
  iterations: 4
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 2263m2 oversize/merged; inset bank block.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    2263m2 oversize/merged; inset bank block.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 87000869 — Olympia National Bank

422 S. Capitol Way, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `b9686dec-1bc6-4395-bd81-31618a8a406c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.900938, 47.044395].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Olympia National Bank 2st temple Neoclassical terra cotta colossal Corinthian pilasters 3 bays front/8 south cornice modillions eagle relief.

Footprint 74.2x37.1m, area 2263.2m2, rectangularity 0.82, u-axis 6.1deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 2263m2 oversize/merged; inset bank block.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 2263m2 oversize/merged; inset bank block.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
