---
nrhp_ref: '78002780'
nrhp_refs_all:
- '78002780'
name: McCleary, Henry, House
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 111 W. 21st Ave.
gers_id: 7acf0f03-f1d8-4d55-8d97-9ca9ca4f07aa
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.1); shipped with quality noted
lon: -122.9015323
lat: 47.029649
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002780.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002780.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002780
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 78002780 — McCleary, Henry, House

111 W. 21st Ave., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `7acf0f03-f1d8-4d55-8d97-9ca9ca4f07aa`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9015323, 47.029649].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

McCleary 2st English Renaissance brick/stone rectangular recessed service wing W porte-cochere.

Footprint 35.1x18.5m, area 549.7m2, rectangularity 0.85, u-axis 0.3deg.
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

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
