---
nrhp_ref: 08001301
nrhp_refs_all:
- 08001301
name: Hawthorne Square
state: washington
county: King
county_slug: king
city: Seattle
address: 4800 Fremont Ave. N.
gers_id: 20a8277d-5298-4137-bd61-9387214323cc
status: finished
publishable: true
held_reason: null
lon: -122.3494154
lat: 47.6641416
eave_height_m: 8.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001301
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Text-only; footprint fit low; multiple buildings as one block.
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint: 2.0
  mean: 3.1
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: identity reads, detail simplified in gaps.
    Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 08001301 — Hawthorne Square

4800 Fremont Ave. N., Seattle, King County, Washington.

Status **finished**. GERS `20a8277d-5298-4137-bd61-9387214323cc`. Anchor (footprint vertex-mean) [-122.3494154, 47.6641416]. Eave 8.0 m, total 11.0 m.

## Evidence

S7: Tudor Revival residential buildings 2 stories+basement, rug-face dark red/brown brick, mill construction concrete foundations; Photos not digitized — text-only. Footprint long thin provisional dist 179m.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; footprint fit low; multiple buildings as one block.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
