---
nrhp_ref: '87000066'
nrhp_refs_all:
- '87000066'
name: Dills, Harrison, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 4 N. Sixteenth Ave.
gers_id: 00fb8362-8bd0-4e40-a38d-0c9def8baabc
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -120.5309177
lat: 46.5974361
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000066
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

# 87000066 — Dills, Harrison, House

4 N. Sixteenth Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `00fb8362-8bd0-4e40-a38d-0c9def8baabc`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5309177, 46.5974361].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

American Foursquare 2st central hip flared eaves, corner bays, stone lower/shingle upper, full+side porch octagonal columns.

Footprint 20.1x16.3m, area 327.7m2, rectangularity 1.0, u-axis -2.9deg.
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
