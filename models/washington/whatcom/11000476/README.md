---
nrhp_ref: '11000476'
nrhp_refs_all:
- '11000476'
name: Lynden Department Store
state: washington
county: Whatcom
county_slug: whatcom
city: Lynden
address: 444 Front St.
gers_id: e464ad67-a4af-4b57-a957-ce96f8b92672
status: held
publishable: false
held_reason: Below judge pass bar (mean 3.3); shipped with quality noted
lon: -122.4528906
lat: 48.9431541
eave_height_m: 10.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000476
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
index: models/washington/whatcom/index.yaml
---

# 11000476 — Lynden Department Store

444 Front St., Lynden, Whatcom County, Washington.

Status **held** (ship everything, quality noted). GERS `e464ad67-a4af-4b57-a957-ce96f8b92672`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-122.4528906, 48.9431541].
County `index.yaml` authoritative for ref → GERS, status, held reason.
`sculpt.py` clean standalone: `python sculpt.py` writes `candidate.gltf` beside it.
Rounds + JUDGE.md in county archive.

## Evidence (S7 only; photos not digitized)

Lynden Dept Store 3st concrete/brick segmental pediment parapet awning repeated openings.

Footprint 42.8x30.4m, area 1297.1m2, rectangularity 1.0, u-axis -64.9deg.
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
