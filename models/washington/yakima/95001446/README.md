---
nrhp_ref: '95001446'
nrhp_refs_all:
- '95001446'
name: Grandview Road--Yellowstone Trail
state: washington
county: Yakima
county_slug: yakima
city: Grandview
address: Grandview Pavement Rd. between Mabton--Sunnyside Rd. and Apple Way
gers_id: 39f517a6-cba9-4e51-a4d9-3d5ca7322480
status: held
publishable: false
held_reason: Road not building; no defensible building footprint.
lon: -119.9427145
lat: 46.2518152
eave_height_m: 0.35
total_height_m: 0.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001446
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.7
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 1.0
  held_reason: Road not building; no defensible building footprint.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Road not building; no defensible building footprint.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Road not
    building; no defensible building footprint.. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 95001446 — Grandview Road--Yellowstone Trail

Grandview Pavement Rd. between Mabton--Sunnyside Rd. and Apple Way, Grandview, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `39f517a6-cba9-4e51-a4d9-3d5ca7322480`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.9427145, 46.2518152].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Grandview Road/Yellowstone Trail historic concrete road segment, NOT a building; low road slab only.

Footprint 11.8x10.1m, area 118.2m2, rectangularity 1.0, u-axis -1.4deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Road not building; no defensible building footprint.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Road not building; no defensible building footprint.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.0, mean 2.7
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
