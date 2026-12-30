---
nrhp_ref: '04001371'
nrhp_refs_all:
- '04001371'
name: Barlow Building
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 211 W. Holly St.
gers_id: fb81a790-cdbb-409c-9e31-aabe0bd39003
status: held
publishable: false
held_reason: Footprint rect0.57 merged/irregular; inset main block.
lon: -122.4815708
lat: 48.7521541
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001371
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
  held_reason: Footprint rect0.57 merged/irregular; inset main block.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint rect0.57 merged/irregular; inset main block.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    rect0.57 merged/irregular; inset main block.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 04001371 — Barlow Building

211 W. Holly St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `fb81a790-cdbb-409c-9e31-aabe0bd39003`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4815708, 48.7521541].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Barlow brick/stucco commercial parapet arched 1st windows.

Footprint 44.8x53.9m, area 1376.3m2, rectangularity 0.57, u-axis 89.9deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint rect0.57 merged/irregular; inset main block.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint rect0.57 merged/irregular; inset main block.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 2.4, mean 2.98
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
