---
nrhp_ref: '83003327'
nrhp_refs_all:
- '83003327'
name: Irondale Jail
state: washington
county: Jefferson
county_slug: jefferson
city: Irondale
address: Moore St.
gers_id: 16e1e6ff-0775-4fc9-99d3-23923cce8fed
status: held
publishable: false
held_reason: Footprint oversize vs 10x20ft jail; inset.
lon: -122.7690504
lat: 48.0447526
eave_height_m: 3.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003327
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.94
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.2
  held_reason: Footprint oversize vs 10x20ft jail; inset.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint oversize vs 10x20ft jail; inset.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    oversize vs 10x20ft jail; inset.. Fix: No stage-5 change; stage-3 candidate passed/held
    as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 83003327 — Irondale Jail

Moore St., Irondale, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `16e1e6ff-0775-4fc9-99d3-23923cce8fed`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7690504, 48.0447526].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Irondale Jail 10x20ft stacked 2x4 walls small high barred windows split-shake roof.

Footprint 20.0x12.5m, area 190.3m2, rectangularity 0.76, u-axis 89.3deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint oversize vs 10x20ft jail; inset.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint oversize vs 10x20ft jail; inset.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.2, mean 2.94
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
