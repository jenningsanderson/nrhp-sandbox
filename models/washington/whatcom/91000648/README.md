---
nrhp_ref: '91000648'
nrhp_refs_all:
- '91000648'
name: US Post Office--Lyden Main
state: washington
county: Whatcom
county_slug: whatcom
city: Lyden
address: 600 Front St.
gers_id: 1b00ed74-0e90-42ce-9ede-55463c9783fe
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.4); shipped with quality noted
lon: -122.454901
lat: 48.9425471
eave_height_m: 5.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000648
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
index: models/washington/whatcom/index.yaml
---

# 91000648 — US Post Office--Lyden Main

600 Front St., Lyden, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `1b00ed74-0e90-42ce-9ede-55463c9783fe`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.454901, 48.9425471].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Lynden PO 1st concrete Starved Classicism flat 5 bays pilasters bas-relief panels.

Footprint 26.0x17.5m, area 355.9m2, rectangularity 0.78, u-axis -64.8deg.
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
