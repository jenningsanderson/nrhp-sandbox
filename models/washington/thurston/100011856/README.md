---
nrhp_ref: '100011856'
nrhp_refs_all:
- '100011856'
name: National Guard Armory - Olympia
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 515 Eastside Street SE
gers_id: 1ba7fa17-5e07-4d5d-8a83-b12ade59a132
status: held
publishable: false
held_reason: Nomination text not digitized.
lon: -122.8890041
lat: 47.0445083
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011856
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

# 100011856 — National Guard Armory - Olympia

515 Eastside Street SE, Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `1ba7fa17-5e07-4d5d-8a83-b12ade59a132`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8890041, 47.0445083].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (text+photos not digitized; footprint/name only)

National Guard Armory Olympia: Text not digitized; armory drill-hall form footprint+Photos inferred.

Footprint 40.5x43.9m, area 1629.4m2, rectangularity 0.92, u-axis -84.5deg.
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
