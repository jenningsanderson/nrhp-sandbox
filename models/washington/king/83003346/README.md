---
nrhp_ref: '83003346'
nrhp_refs_all:
- '83003346'
name: Times Building
state: washington
county: King
county_slug: king
city: Seattle
address: 414 Olive Way
gers_id: 00e4c715-99b8-41bc-8326-9620bfe867dc
status: finished
publishable: true
held_reason: null
lon: -122.3381711
lat: 47.612532
eave_height_m: 26.0
total_height_m: 31.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003346
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 3.5
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: identity reads, detail simplified in gaps.
    Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 83003346 — Times Building

414 Olive Way, Seattle, King County, Washington.

Status **finished**. GERS `00e4c715-99b8-41bc-8326-9620bfe867dc`. Anchor (footprint vertex-mean) [-122.3381711, 47.612532]. Eave 26.0 m, total 31.2 m.

## Evidence

S7: steel/concrete triangular plan apex south, 5 stories Fourth 7 Fifth, base 1-2, terra-cotta intermediate cornice, 17ft arch eagles; Photo p1 viewed arched arcade block.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Triangular plan simplified footprint.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
