---
nrhp_ref: '84003485'
nrhp_refs_all:
- '84003485'
name: Cobb Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1301-1309 4th Ave.
gers_id: 603b9a30-9680-4402-b6e8-c570fe00e2fb
status: finished
publishable: true
held_reason: null
lon: -122.3352917
lat: 47.6174958
eave_height_m: 38.0
total_height_m: 41.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003485.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003485.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003485
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint fragment/wrong height, fit low; rounded corner squared.
  scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint: 2.0
  mean: 3.0
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 84003485 — Cobb Building

1301-1309 4th Ave., Seattle, King County, Washington.

Status **finished**. GERS `603b9a30-9680-4402-b6e8-c570fe00e2fb`. Anchor (footprint vertex-mean) [-122.3352917, 47.6174958]. Eave 38.0 m, total 41.0 m.

## Evidence

S7: 11 stories+penthouse Beaux-Arts/Commercial, brick+terra cotta, 107x120ft lower plan, L upper, rounded corner, 6 bays paired windows, 2-story terra-cotta storefront base, capital; Photo p1 viewed: tall brick block. Matched footprint 20x14m/h101.8 is a fragment, S7 dims used at anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint fragment/wrong height, fit low; rounded corner squared.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 2.0, mean 3.0. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
