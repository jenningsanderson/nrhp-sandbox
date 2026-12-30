---
nrhp_ref: '16000474'
nrhp_refs_all:
- '16000474'
name: Seattle Art Museum
state: washington
county: King
county_slug: king
city: Seattle
address: 1400 E. Prospect St.
gers_id: 0314651a-00a5-4c2b-9a36-e89558dc66ac
status: finished
publishable: true
held_reason: null
lon: -122.3143183
lat: 47.6303119
eave_height_m: 8.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000474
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

# 16000474 — Seattle Art Museum

1400 E. Prospect St., Seattle, King County, Washington.

Status **finished**. GERS `0314651a-00a5-4c2b-9a36-e89558dc66ac`. Anchor (footprint vertex-mean) [-122.3143183, 47.6303119]. Eave 8.0 m, total 10.0 m.

## Evidence

S7: Art Moderne concrete/sandstone museum, single-story front west facade terrace; Photos NOT digitized — text-only. Footprint named Seattle Asian Art Museum.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; wings/terrace simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
