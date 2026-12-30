---
nrhp_ref: '83003331'
nrhp_refs_all:
- '83003331'
name: Rover, Hanna, House
state: washington
county: Jefferson
county_slug: jefferson
city: Center
address: Chimacum-Center Rd.
gers_id: 8920b2e9-7b65-4f0c-b8ad-94bce543d2f8
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7710755
lat: 47.972924
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003331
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

# 83003331 — Rover, Hanna, House

Chimacum-Center Rd., Center, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `8920b2e9-7b65-4f0c-b8ad-94bce543d2f8`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7710755, 47.972924].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Rover L-plan 2st central+wing gables cut corners corner porch semi-pyramidal turned posts rustic siding.

Footprint 15.5x10.1m, area 156.5m2, rectangularity 1.0, u-axis -12.8deg.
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
