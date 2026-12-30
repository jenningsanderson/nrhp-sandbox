---
nrhp_ref: '02000251'
nrhp_refs_all:
- '02000251'
name: Erickson, Jonas and Maria Lovisa, Farmstead
state: washington
county: Thurston
county_slug: thurston
city: Rochester
address: 13121 Independence Rd.
gers_id: 989a9b5e-1032-46a9-bbd7-ea008d76c61f
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.1); shipped with quality noted
lon: -123.1544024
lat: 46.795193
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000251
  review: JUDGE.md
quality:
  verdict: HELD
  score: 3.1
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 3.0
  held_reason: Below pass bar; shipped noted
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Ornament/opening
    detail simplified vs nomination photo. Fix: No stage-5 change; stage-3 candidate
    passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 02000251 — Erickson, Jonas and Maria Lovisa, Farmstead

13121 Independence Rd., Rochester, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `989a9b5e-1032-46a9-bbd7-ea008d76c61f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-123.1544024, 46.795193].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Erickson farmstead house 1.5st cross-gabled T front gable overhang brackets drop siding; matched small footprint, farmstead complex other buildings.

Footprint 10.0x5.8m, area 58.3m2, rectangularity 1.0, u-axis -27.5deg.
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

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0, mean 3.1
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
