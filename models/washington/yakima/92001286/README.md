---
nrhp_ref: '92001286'
nrhp_refs_all:
- '92001286'
name: Goodman, Daniel, House
state: washington
county: Yakima
county_slug: yakima
city: Yakima
address: 701 S. 3rd Ave.
gers_id: 5dddded5-68a5-4ee0-a400-254f2c2bb0e3
status: held
publishable: false
held_reason: Footprint 1262m2 church-subtype merged; inset house model.
lon: -120.5090692
lat: 46.5906052
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001286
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
  held_reason: Footprint 1262m2 church-subtype merged; inset house model.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 1262m2 church-subtype merged; inset house model.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    1262m2 church-subtype merged; inset house model.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 92001286 — Goodman, Daniel, House

701 S. 3rd Ave., Yakima, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `5dddded5-68a5-4ee0-a400-254f2c2bb0e3`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-120.5090692, 46.5906052].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

2st stone house hip roof arched windows Tuscan veranda.

Footprint 52.5x30.9m, area 1262.2m2, rectangularity 0.78, u-axis 89.9deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 1262m2 church-subtype merged; inset house model.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 1262m2 church-subtype merged; inset house model.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.2, mean 2.94
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
