---
nrhp_ref: '15000500'
nrhp_refs_all:
- '15000500'
name: Schmidt, Trueman and Virginia, House
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 2832 Maringo Rd. SE.
gers_id: d0c30505-f426-40c7-afaa-26421ddd6b1d
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.8939264
lat: 47.0222909
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000500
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
index: models/washington/thurston/index.yaml
---

# 15000500 — Schmidt, Trueman and Virginia, House

2832 Maringo Rd. SE., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `d0c30505-f426-40c7-afaa-26421ddd6b1d`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8939264, 47.0222909].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Schmidt Modern Ranch obtuse S-shape low gables ends covered porch flagstone patio brick/vertical cedar shake 2 short brick chimneys garage NW large windows.

Footprint 28.9x16.2m, area 297.7m2, rectangularity 0.64, u-axis -59.8deg.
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
