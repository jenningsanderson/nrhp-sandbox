---
nrhp_ref: '82004220'
nrhp_refs_all:
- '82004220'
name: Gagen-Sherlock House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1906 Cherry St.
gers_id: 879516b1-a41c-4053-97ad-afb3fb1f257f
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.7694023
lat: 48.1296928
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004220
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 82004220 — Gagen-Sherlock House

1906 Cherry St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `879516b1-a41c-4053-97ad-afb3fb1f257f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7694023, 48.1296928].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Gagen-Sherlock 2st cross-gable 3 polygonal 2st bays shiplap entry porch.

Footprint 10.9x17.7m, area 153.0m2, rectangularity 0.79, u-axis 78.4deg.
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
