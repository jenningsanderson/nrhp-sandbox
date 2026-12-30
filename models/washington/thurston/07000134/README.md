---
nrhp_ref: '07000134'
nrhp_refs_all:
- '07000134'
name: General Administration Building
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 210 11th Ave. SW
gers_id: 88c3dfea-cd07-4ee2-ae92-03f1a5a39e41
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.9026544
lat: 47.0383687
eave_height_m: 14.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000134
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
index: models/washington/thurston/index.yaml
---

# 07000134 — General Administration Building

210 11th Ave. SW, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `88c3dfea-cd07-4ee2-ae92-03f1a5a39e41`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9026544, 47.0383687].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

General Administration 4st International 216x120ft off-white concrete window banding concrete awnings sandstone pylon W of entry brass seal flat parapet penthouses.

Footprint 69.4x70.1m, area 4677.6m2, rectangularity 0.96, u-axis -0.0deg.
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
