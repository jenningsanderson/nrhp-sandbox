---
nrhp_ref: '12000087'
nrhp_refs_all:
- '12000087'
name: Axtell, Dr. William H. and Frances C., House
state: washington
county: Whatcom
county_slug: whatcom
city: Bellingham
address: 413 E. Maple St.
gers_id: 688ff75d-da51-4c6f-ab25-8840d38c1843
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.4782146
lat: 48.7454495
eave_height_m: 9.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000087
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
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/whatcom/index.yaml
---

# 12000087 — Axtell, Dr. William H. and Frances C., House

413 E. Maple St., Bellingham, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `688ff75d-da51-4c6f-ab25-8840d38c1843`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4782146, 48.7454495].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Axtell 3st hip pent roof parapet 2st portico/balcony bay windows stone foundation.

Footprint 18.4x17.7m, area 266.7m2, rectangularity 0.82, u-axis -45.3deg.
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
