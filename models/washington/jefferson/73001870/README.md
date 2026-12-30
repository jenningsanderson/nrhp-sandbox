---
nrhp_ref: '73001870'
nrhp_refs_all:
- '73001870'
name: Bartlett, Frank, House
state: washington
county: Jefferson
county_slug: jefferson
city: Port Townsend
address: 314 Polk St.
gers_id: 3b39960f-238a-4125-a4ae-7bcf06f4d9fe
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.7591326
lat: 48.1146312
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001870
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
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-S7 (photos not digitized). Largest:
    Ornament/opening detail simplified vs nomination photo. Fix: No stage-5 change;
    stage-3 candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/jefferson/index.yaml
---

# 73001870 — Bartlett, Frank, House

314 Polk St., Port Townsend, Jefferson County, Washington.

Status **held** (ship everything, quality noted). GERS `3b39960f-238a-4125-a4ae-7bcf06f4d9fe`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.7591326, 48.1146312].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Bartlett French Provincial mansard front bay alcoves arches enclosed glass porch.

Footprint 28.5x19.8m, area 351.3m2, rectangularity 0.62, u-axis 31.4deg.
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
