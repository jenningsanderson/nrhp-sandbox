---
nrhp_ref: '82004211'
nrhp_refs_all:
- '82004211'
name: Creaser Hotel
state: washington
county: Ferry
county_slug: ferry
city: Republic
address: 664 Church Ln.
gers_id: a9dc6e34-7efc-4003-bc38-ca920d231fab
status: finished
publishable: true
held_reason: null
lon: -118.7353831
lat: 48.6472865
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004211
  review: JUDGE.md (county archive; not in git)
quality:
  verdict: PASS
  score: 3.5
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  held_reason: null
  iterations: 5
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Same-agent critical judge render-vs-photo/S7. Largest: Porch/gable. Fix: Porch+addition verified.'
sculpt: sculpt.py
index: models/washington/ferry/index.yaml
---

# 82004211 — Creaser Hotel

664 Church Ln., Republic, Ferry County, Washington.

Status **finished** (ship everything, quality noted). GERS `a9dc6e34-7efc-4003-bc38-ca920d231fab`.
Anchor (footprint vertex-mean, Overture 2026-12-16.0): [-118.7353831, 48.6472865].
The county `index.yaml` is authoritative for NRHP ref → GERS, status, held reason.
`sculpt.py` is clean and standalone: `uv run python sculpt.py` writes `candidate.gltf`
beside it (the final judged model). Stage rounds + full judge text are in the
county archive (`rounds/stage-*.gltf`, `JUDGE.md`), not in git.

## Evidence (nomination Section 7 read, photos viewed where digitized)

S7: 2-story gable frame shiplap, hip porch two sides bracketed posts pierced bargeboards, 1-story gable addition east, brick chimney, 2/2 sash. Photo: gable front porch.

## Stages

1. Footprint lock + massing — plan/orientation/scale from Overture footprint, roof form/silhouette.
2. Identity — openings/bays and recognisable features added.
3. Materials + refinement — candidate judged (same-agent critical judge, labelled).
4. Judge gate — same geometry as stage 3, scored; largest discrepancy: Porch/gable
5. Fix loop + re-judge — Porch+addition verified

## Gaps / inferred

- Signboard/bargeboards omitted

## Judge / review summary

Same-agent critical judge render-vs-photo/S7. Largest: Porch/gable. Fix: Porch+addition verified.
Final scores: {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5} (mean 3.5). Verdict: PASS.
Same-agent critical judge (sculptor = judge; delegation depth limit) — NOT
independent review; queued for separate re-review.
