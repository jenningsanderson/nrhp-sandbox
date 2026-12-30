---
nrhp_ref: '14000849'
nrhp_refs_all:
- '14000849'
name: Hamilton-Worthington House
state: washington
county: Jefferson
county_slug: jefferson
city: Quilcene
address: 101 E. Columbia St.
gers_id: 36624eaf-8b8d-4639-af6b-2210da43a8f5
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.8776973
lat: 47.8283847
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000849
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.3
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 4.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 14000849 — Hamilton-Worthington House

101 E. Columbia St., Quilcene, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `36624eaf-8b8d-4639-af6b-2210da43a8f5`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8776973, 47.8283847].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Hamilton-Worthington 2st (orig 3st mansard removed 1932 now gable) moved/restored siding varieties.

Footprint 16.1x12.4m, area 200.3m2, rectangularity 1.0, u-axis -89.5deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Ornament/opening detail simplified vs nomination photo
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0, mean 3.3
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
