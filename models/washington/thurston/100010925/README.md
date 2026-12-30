---
nrhp_ref: '100010925'
nrhp_refs_all:
- '100010925'
name: Radio Station KGY
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 1700 Marine Drive NE
gers_id: 96ce3017-febb-4d2a-88bd-a611be4a225c
status: held
publishable: false
held_reason: Nomination text not digitized.
lon: -122.9037396
lat: 47.0588175
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010925
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.92
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 2.6
  held_reason: Nomination text not digitized.
  iterations: 4
  confidence: high
  provisional: false
  footprint_mismatch: Nomination text not digitized.
  gaps_count: 4
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Nomination text not digitized.. Fix: No stage-5 change; stage-3 candidate passed/held
    as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 100010925 — Radio Station KGY

1700 Marine Drive NE, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `96ce3017-febb-4d2a-88bd-a611be4a225c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.9037396, 47.0588175].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (text+photos not digitized; footprint/name only)

Radio Station KGY: Text not digitized; studio form footprint+Photos inferred, tower not modelled as building.

Footprint 17.8x26.2m, area 314.9m2, rectangularity 0.68, u-axis 3.6deg.
Photos NOT digitized — not photo-reviewed.
Text NOT digitized.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Nomination text not digitized.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Nomination Text PDF not digitized; form inferred from footprint/photo/name
- Nomination text not digitized.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.6, mean 2.92
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
