---
nrhp_ref: '100004460'
nrhp_refs_all:
- '100004460'
name: Eng, Jim and Betty, House
state: washington
county: King
county_slug: king
city: Seattle
address: 8310 Beacon Ave. S.
gers_id: c8f4ba93-983f-422d-9d26-45bacd445990
status: finished
publishable: true
held_reason: null
lon: -122.2874985
lat: 47.5293584
eave_height_m: 3.6
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004460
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
    features: 3.5
    materials: 3.5
    footprint: 3.5
  mean: 3.5
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 100004460 — Eng, Jim and Betty, House

8310 Beacon Ave. S., Seattle, King County, Washington.

Status **finished**. GERS `c8f4ba93-983f-422d-9d26-45bacd445990`. Anchor (footprint vertex-mean) [-122.2874985, 47.5293584]. Eave 3.6 m, total 4.3 m.

## Evidence

S7: mid-century modern ~2500sqft, tan Roman stacked brick, flat-roof entry on wood beams, 3 large 6x6.5ft picture windows E, triangular clerestories, stone fireplace/chimney, carport; Photos not digitized — text-only.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; carport omitted, clerestory as glass band.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.5. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
