---
nrhp_ref: '87000058'
nrhp_refs_all:
- '87000058'
name: Grandview High School
state: washington
county: Yakima
county_slug: yakima
city: Grandview
address: 913 W. Second St.
gers_id: 07808a84-66dc-4a86-b178-c12385a7ed7f
status: held
publishable: false
held_reason: Campus-scale footprint 2607m2; inset main block.
lon: -119.9149393
lat: 46.2552446
eave_height_m: 8.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000058
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.02
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.6
  held_reason: Campus-scale footprint 2607m2; inset main block.
  iterations: 4
  confidence: medium
  provisional: true
  footprint_mismatch: Campus-scale footprint 2607m2; inset main block.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Hip roof
    vs photo flat roof. Fix: No stage-5 change; stage-3 candidate passed/held as judged,
    shipped with quality noted'
sculpt: sculpt.py
index: models/washington/yakima/index.yaml
---

# 87000058 — Grandview High School

913 W. Second St., Grandview, Yakima County, Washington.

Status **held** (ship everything, quality noted). GERS `07808a84-66dc-4a86-b178-c12385a7ed7f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-119.9149393, 46.2552446].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Grandview HS brick WPA 1937, 2st hip, regular classroom fenestration, central entry.

Footprint 62.7x58.6m, area 2607.2m2, rectangularity 0.71, u-axis 0.0deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Hip roof vs photo flat roof
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Campus-scale footprint 2607m2; inset main block.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.6, mean 3.02
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
