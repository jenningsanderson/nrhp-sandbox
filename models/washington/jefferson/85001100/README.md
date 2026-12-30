---
nrhp_ref: '85001100'
nrhp_refs_all:
- '85001100'
name: Coleman-Furlong House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1253 Umatilla Ave.
gers_id: 14a1a3f2-a8a1-4f02-80dd-a06beacc26f6
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7910398
lat: 48.1248538
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001100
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

# 85001100 — Coleman-Furlong House

1253 Umatilla Ave., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `14a1a3f2-a8a1-4f02-80dd-a06beacc26f6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7910398, 48.1248538].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Coleman-Furlong 1.5st complex hip/gable wrap porch NE drop/shingle eyebrow/shed dormers.

Footprint 16.0x21.0m, area 273.8m2, rectangularity 0.82, u-axis -37.8deg.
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
