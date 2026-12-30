---
nrhp_ref: '70000648'
nrhp_refs_all:
- '70000648'
name: Whatcom Museum of History and Art
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 121 Prospect St.
gers_id: a0fe2315-ffd7-4c7e-bf3e-a9e917c4fae4
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4813733
lat: 48.7526454
eave_height_m: 9.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000648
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 70000648 — Whatcom Museum of History and Art

121 Prospect St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `a0fe2315-ffd7-4c7e-bf3e-a9e917c4fae4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4813733, 48.7526454].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Whatcom Museum/Old City Hall red brick Chuckanut trim center bell tower destroyed 1962 not replaced steep roof; present form.

Footprint 24.2x28.6m, area 537.8m2, rectangularity 0.78, u-axis 0.4deg.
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
