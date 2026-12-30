---
nrhp_ref: '04001370'
nrhp_refs_all:
- '04001370'
name: Daylight Building
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 1201-1213 N. State St.
gers_id: 8273f17c-e796-401d-a04e-4f71cd34d1bf
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4786141
lat: 48.7477698
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001370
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
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 04001370 — Daylight Building

1201-1213 N. State St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `8273f17c-e796-401d-a04e-4f71cd34d1bf`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4786141, 48.7477698].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Daylight 2st sandstone/dark red brick flat parapet cornice 110x120ft storefront+upper openings.

Footprint 34.5x34.3m, area 1169.7m2, rectangularity 0.99, u-axis 45.8deg.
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
