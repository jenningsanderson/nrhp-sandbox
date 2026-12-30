---
nrhp_ref: '71000870'
nrhp_refs_all:
- '71000870'
name: Point Wilson Lighthouse
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: On a point of land between Juan de Fuca Strait and Admiralty Inlet
gers_id: 124561ee-84a2-43f9-a2b0-ed71595fb728
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7547455
lat: 48.144173
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000870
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

# 71000870 — Point Wilson Lighthouse

On a point of land between Juan de Fuca Strait and Admiralty Inlet, Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `124561ee-84a2-43f9-a2b0-ed71595fb728`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7547455, 48.144173].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Point Wilson Lighthouse octagonal tower + fog signal house.

Footprint 9.4x9.3m, area 87.6m2, rectangularity 0.99, u-axis 22.6deg.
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
