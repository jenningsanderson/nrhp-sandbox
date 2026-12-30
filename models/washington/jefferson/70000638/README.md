---
nrhp_ref: '70000638'
nrhp_refs_all:
- '70000638'
name: Manresa Hall
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: Sheridan St.
gers_id: 73137dee-4656-417e-8350-c2b2cfc798d7
status: held
publishable: false
held_reason: Footprint rect0.39 merged/long; bounds model.
lon: -122.7900997
lat: 48.1046439
eave_height_m: 10.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000638
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.98
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.4
  held_reason: Footprint rect0.39 merged/long; bounds model.
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint rect0.39 merged/long; bounds model.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Central turret/spire
    missing vs photo. Fix: Added main turret/spire'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 70000638 — Manresa Hall

Sheridan St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `73137dee-4656-417e-8350-c2b2cfc798d7`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7900997, 48.1046439].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Manresa Hall brick/stucco slate turret Rhine-castle long block.

Footprint 63.1x14.2m, area 350.6m2, rectangularity 0.39, u-axis -89.6deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Central turret/spire missing vs photo
5. Fix loop + re-judge — Added main turret/spire

## Gaps / inferred

- Footprint rect0.39 merged/long; bounds model.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.4, mean 2.98
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
