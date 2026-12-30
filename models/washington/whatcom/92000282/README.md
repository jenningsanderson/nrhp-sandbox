---
nrhp_ref: '92000282'
nrhp_refs_all:
- '92000282'
name: B. P. O. E. Building
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 1412--1414 Cornwall Ave.
gers_id: 47b1ead8-c8f4-4f62-9368-691d6dfc82e6
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.4766894
lat: 48.751041
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000282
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
index: models/washington/whatcom/index.yaml
---

# 92000282 — B. P. O. E. Building

1412--1414 Cornwall Ave., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `47b1ead8-c8f4-4f62-9368-691d6dfc82e6`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4766894, 48.751041].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

BPOE Elks 2st+half basement buff Roman brick Neoclassical 55ft front/125 deep stone cornice/parapet/pilasters arched 2nd windows.

Footprint 39.5x16.4m, area 642.0m2, rectangularity 0.99, u-axis -44.0deg.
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
