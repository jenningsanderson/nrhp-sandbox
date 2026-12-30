---
nrhp_ref: '100000990'
nrhp_refs_all:
- '100000990'
name: F/V WESTERN FLYER (purse seiner)
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 919 Haines Pl.
gers_id: 9dd2ce49-6af6-4b07-baa1-755005c82a3f
status: held
publishable: false
held_reason: Boat, footprint is building polygon; vessel sculpt only.
lon: -122.7809961
lat: 48.1065418
eave_height_m: 2.2
total_height_m: 3.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000990
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.6
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 1.0
  held_reason: Boat, footprint is building polygon; vessel sculpt only.
  iterations: 4
  confidence: high
  provisional: false
  footprint_mismatch: Boat, footprint is building polygon; vessel sculpt only.
  gaps_count: 3
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Boat, footprint is building polygon; vessel sculpt only.. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 100000990 — F/V WESTERN FLYER (purse seiner)

919 Haines Pl., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `9dd2ce49-6af6-4b07-baa1-755005c82a3f`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7809961, 48.1065418].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

F/V Western Flyer purse seiner boat 71ft waterline 19.3ft beam wood hull/deckhouse/mast; footprint is commercial building polygon, wrong identity. Vessel form inset held.

Footprint 40.7x20.1m, area 815.5m2, rectangularity 1.0, u-axis -89.3deg.
Photos NOT digitized — not photo-reviewed.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Boat, footprint is building polygon; vessel sculpt only.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Nomination Photos PDF not digitized; not photo-reviewed, detail from S7/footprint
- Boat, footprint is building polygon; vessel sculpt only.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 1.0, mean 2.6
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
