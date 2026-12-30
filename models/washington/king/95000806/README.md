---
nrhp_ref: '95000806'
nrhp_refs_all:
- '95000806'
name: Lyon Building
state: washington
county: King
county_slug: king
city: Seattle
address: 607 Third Ave.
gers_id: d1fdfcdc-62ea-4220-8d71-c58aaa5de584
status: finished
publishable: true
held_reason: null
lon: -122.3314008
lat: 47.6021865
eave_height_m: 24.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000806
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

# 95000806 — Lyon Building

607 Third Ave., Seattle, King County, Washington.

Status **finished**. GERS `d1fdfcdc-62ea-4220-8d71-c58aaa5de584`. Anchor (footprint vertex-mean) [-122.3314008, 47.6021865]. Eave 24.0 m, total 26.0 m.

## Evidence

S7: Chicago School brick/terra-cotta, stone foundation; Photo p1 viewed: 6-story block, regular bays, storefront, cornice (Morrison Hotel).

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint includes hotel complex.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
