---
nrhp_ref: '87000060'
nrhp_refs_all:
- '87000060'
name: Grandview State Bank
state: washington
county: Yakima
county_slug: yakima
city: Grandview
address: 100 W. Second St.
gers_id: cb4b8181-869c-44be-ae86-dd342e8e48dc
status: held
publishable: false
held_reason: Footprint oversize for 1st bank; inset.
lon: -119.9024708
lat: 46.2546046
eave_height_m: 5.6
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000060
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.06
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.8
  held_reason: Footprint oversize for 1st bank; inset.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint oversize for 1st bank; inset.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    oversize for 1st bank; inset.. Fix: No stage-5 change; stage-3 candidate passed/held
    as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000060 — Grandview State Bank

100 W. Second St., Grandview, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `cb4b8181-869c-44be-ae86-dd342e8e48dc`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.9024708, 46.2546046].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Grandview State Bank 1st Neoclassical sandstone veneer pilasters dentil cornice.

Footprint 42.1x21.4m, area 845.9m2, rectangularity 0.94, u-axis 0.2deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint oversize for 1st bank; inset.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint oversize for 1st bank; inset.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.8, mean 3.06
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
