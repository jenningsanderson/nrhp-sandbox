---
nrhp_ref: '100006702'
nrhp_refs_all:
- '100006702'
name: Landes, Colonel Henry, House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 1034 Franklin St.
gers_id: 9d0d2283-f51d-4b7c-a362-c4286509c50c
status: held
publishable: false
held_reason: Nomination text not digitized.
lon: -122.7605046
lat: 48.1161509
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006702.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006702.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006702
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

# 100006702 — Landes, Colonel Henry, House

1034 Franklin St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `9d0d2283-f51d-4b7c-a362-c4286509c50c`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7605046, 48.1161509].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (text+photos not digitized; footprint/name only)

Landes House: Text not digitized; house form footprint+Photos inferred.

Footprint 17.7x13.6m, area 225.1m2, rectangularity 0.94, u-axis -57.8deg.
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
