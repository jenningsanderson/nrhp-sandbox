---
nrhp_ref: '88000605'
nrhp_refs_all:
- '88000605'
name: Yakima Indian Agency Building
state: washington
county: Yakima
county_slug: yakima
city: Toppenish
address: 1 S. Elm
gers_id: f9d48944-1ffd-401a-af6c-90c418d3124e
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.315456
lat: 46.379031
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000605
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
index: models/washington/yakima/index.yaml
---

# 88000605 — Yakima Indian Agency Building

1 S. Elm, Toppenish, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `f9d48944-1ffd-401a-af6c-90c418d3124e`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.315456, 46.379031].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Yakima Indian Agency 2st brick Classical Revival flat + tile skirt corner parapets Ionic portico fanlight.

Footprint 22.2x16.7m, area 369.0m2, rectangularity 0.99, u-axis -43.3deg.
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
