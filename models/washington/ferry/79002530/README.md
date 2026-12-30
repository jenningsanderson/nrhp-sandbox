---
nrhp_ref: '79002530'
nrhp_refs_all:
- '79002530'
name: Ansorge Hotel
state: washington
county: Ferry
county_slug: ferry
city: Curlew
address: River St. and Railroad Ave.
gers_id: c724f84a-3386-45e2-a8fe-9a2a82c20c51
status: finished
publishable: true
held_reason: null
lon: -118.5987556
lat: 48.8836993
eave_height_m: 7.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002530
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: HELD-QUALITY (shipped, noted)
  score: 3.4
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  held_reason: null
  iterations: 5
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Corner bays/balcony. Fix: Bays+balcony
    verified vs photo.'
sculpt: sculpt.py
index: models/washington/ferry/index.yaml
---

# 79002530 — Ansorge Hotel

River St. and Railroad Ave., Curlew, Ferry County, Washington.

Status **finished** (ship everything, quality noted). GERS `c724f84a-3386-45e2-a8fe-9a2a82c20c51`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.5987556, 48.8836993].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: rectangular 2-story wood hotel, corner window bays + central balcony projecting from parapet shed roof, entablature at 2nd floor, rubble foundation. Photo: pale block corner bays balcony storefronts.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Corner bays/balcony
5. Fix loop + re-judge — Bays+balcony verified vs photo

## Gaps / inferred

- Footprint fill 0.59; rectangular form centred

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Corner bays/balcony. Fix: Bays+balcony verified vs photo.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0} (mean 3.4). Verdict: HELD-QUALITY (shipped, noted).
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
