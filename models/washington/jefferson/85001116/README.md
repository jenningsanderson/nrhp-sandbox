---
nrhp_ref: '85001116'
nrhp_refs_all:
- '85001116'
name: Trumbull, John, House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 925 Wilson St.
gers_id: 86dbf4e4-69ce-4b7b-bb28-93188d729a6e
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7884798
lat: 48.1068528
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001116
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
index: models/washington/jefferson/index.yaml
---

# 85001116 — Trumbull, John, House

925 Wilson St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `86dbf4e4-69ce-4b7b-bb28-93188d729a6e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7884798, 48.1068528].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Trumbull 1.5st hip/gable wrap verandah turned posts spindle frieze fish-scale mansard section polygonal bays sunburst.

Footprint 15.9x11.0m, area 160.2m2, rectangularity 0.92, u-axis -0.2deg.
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
