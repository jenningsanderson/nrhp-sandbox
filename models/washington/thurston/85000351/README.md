---
nrhp_ref: '85000351'
nrhp_refs_all:
- '85000351'
name: Meyer House
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 1136 E. Bay Dr.
gers_id: bbac7a19-f266-4d70-8b2a-f3b48a3db5d4
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.893083
lat: 47.0545396
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000351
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

# 85000351 — Meyer House

1136 E. Bay Dr., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `bbac7a19-f266-4d70-8b2a-f3b48a3db5d4`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.893083, 47.0545396].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Meyer 2st concrete block imitating stone hip monumental entry columns balcony at eave belt/quoins darker block verandah S rounded portico/stairs.

Footprint 14.5x15.1m, area 181.8m2, rectangularity 0.83, u-axis -86.7deg.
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
