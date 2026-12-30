---
nrhp_ref: '100002706'
nrhp_refs_all:
- '100002706'
name: Capital Savings and Loan Association
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 425 Franklin St.
gers_id: dc21a50b-22db-45cc-b9f3-f5f2b3e629ef
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.8995186
lat: 47.0444687
eave_height_m: 7.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002706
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

# 100002706 — Capital Savings and Loan Association

425 Franklin St., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `dc21a50b-22db-45cc-b9f3-f5f2b3e629ef`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8995186, 47.0444687].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Capital Savings modern bank basalt base random range parged concrete metal louver screen curved glass entry canopy reflecting pools.

Footprint 28.5x27.9m, area 726.7m2, rectangularity 0.91, u-axis -83.8deg.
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
