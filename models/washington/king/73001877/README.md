---
nrhp_ref: '73001877'
nrhp_refs_all:
- '73001877'
name: King Street Station
state: washington
county: King
county_slug: king
city: Seattle
address: 3rd St., S. and S. King St.
gers_id: 36a37eb6-7258-4490-aa9c-23812f513c1b
status: finished
publishable: true
held_reason: null
lon: -122.3310273
lat: 47.5988289
eave_height_m: 14.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001877
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint merged fit low; train shed excluded; clock simplified.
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

# 73001877 — King Street Station

3rd St., S. and S. King St., Seattle, King County, Washington.

Status **finished**. GERS `36a37eb6-7258-4490-aa9c-23812f513c1b`. Anchor (footprint vertex-mean) [-122.3310273, 47.5988289]. Eave 14.0 m, total 18.0 m.

## Evidence

S7: red brick station terra-cotta/cast-stone ornament, tile roof, campanile tower after St Marks Venice, rectangular building; Photo p1 viewed: clock tower, low station block. Footprint is King Street Center merged.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint merged fit low; train shed excluded; clock simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
