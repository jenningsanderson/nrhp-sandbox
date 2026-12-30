---
nrhp_ref: '82004299'
nrhp_refs_all:
- '82004299'
name: Olympia Public Library
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: S. Franklin and E. 7th
gers_id: e02d2c14-f70c-4b18-b89f-0a42d66ea024
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.8985163
lat: 47.0427646
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004299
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

# 82004299 — Olympia Public Library

S. Franklin and E. 7th, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `e02d2c14-f70c-4b18-b89f-0a42d66ea024`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8985163, 47.0427646].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Olympia Public Library square corner entry buff brick terra cotta/red brick formal stair lamp standards rear addition.

Footprint 32.8x21.6m, area 621.6m2, rectangularity 0.88, u-axis -84.1deg.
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
