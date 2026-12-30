---
nrhp_ref: '100006061'
nrhp_refs_all:
- '100006061'
name: Christian Congregation Church of Port Ludlow
state: washington
county: Jefferson
county_slug: jefferson
city: Port Ludlow
address: 11 Werner Rd.
gers_id: 8c4bdbfe-3e0f-41ef-8b68-af76385f5a56
status: held
publishable: false
held_reason: Nomination text not digitized.
lon: -122.7004732
lat: 47.9368139
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006061
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.96
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 2.8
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
index: models/washington/jefferson/index.yaml
---

# 100006061 — Christian Congregation Church of Port Ludlow

11 Werner Rd., Port Ludlow, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `8c4bdbfe-3e0f-41ef-8b68-af76385f5a56`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7004732, 47.9368139].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (text+photos not digitized; footprint/name only)

Christian Congregation Church Port Ludlow: Text not digitized; church form footprint+Photos inferred.

Footprint 15.4x8.2m, area 125.9m2, rectangularity 1.0, u-axis 65.8deg.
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

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.8, mean 2.96
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
