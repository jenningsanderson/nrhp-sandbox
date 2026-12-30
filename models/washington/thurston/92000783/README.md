---
nrhp_ref: '92000783'
nrhp_refs_all:
- '92000783'
name: Steele, Alden Hatch, House
state: washington
county: Thurston
county_slug: thurston
city: Olympia
address: 1010 S. Franklin St.
gers_id: 68ec43f9-b352-41cf-a03b-413f93585505
status: held
publishable: false
held_reason: Footprint 2617m2 commercial merged; inset house scale.
lon: -122.8978292
lat: 47.0394982
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000783
  review: JUDGE.md
quality:
  verdict: HELD
  score: 2.82
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 1.6
  held_reason: Footprint 2617m2 commercial merged; inset house scale.
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 2617m2 commercial merged; inset house scale.
  gaps_count: 2
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Footprint
    2617m2 commercial merged; inset house scale.. Fix: No stage-5 change; stage-3
    candidate passed/held as judged, shipped with quality noted'
sculpt: sculpt.py
index: models/washington/thurston/index.yaml
---

# 92000783 — Steele, Alden Hatch, House

1010 S. Franklin St., Olympia, Thurston County, Washington.

Status **held** (ship everything, quality noted). GERS `68ec43f9-b352-41cf-a03b-413f93585505`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.8978292, 47.0394982].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7+photos)

Steele 1869 2st wood vernacular Victorian hip rectangular 36x32ft rear additions bluff above Franklin.

Footprint 77.9x38.4m, area 2616.9m2, rectangularity 0.88, u-axis 6.4deg.
Photos PDF p.1 viewed in contact sheet vs stage-3 render.
Section 7 read from Text PDF.

## Stages

1. Footprint lock + massing.
2. Identity — openings/bays/features.
3. Materials + refinement — candidate judged.
4. Judge gate — same geometry as stage 3; largest discrepancy: Footprint 2617m2 commercial merged; inset house scale.
5. No fix round; final = stage 3 as judged.

## Gaps / inferred

- Footprint 2617m2 commercial merged; inset house scale.
- Unseen elevations inferred plain; ornament simplified to bands/panels

## Judge / review summary

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.6, mean 2.82
Verdict: HELD
Same-agent critical judge (sculptor = judge; depth limit) — NOT independent
review; queued for separate re-review.
