---
nrhp_ref: '74001960'
nrhp_refs_all:
- '74001960'
name: Union Station
state: washington
county: King
county_slug: king
city: Seattle
address: 4th, S. and S. Jackson Sts.
gers_id: e2c2cacf-4bca-415c-8f0c-2341ae026e55
status: finished
publishable: true
held_reason: null
lon: -122.3285419
lat: 47.597918
eave_height_m: 17.0
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001960
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Merged footprint; train shed excluded.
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

# 74001960 — Union Station

4th, S. and S. Jackson Sts., Seattle, King County, Washington.

Status **finished**. GERS `e2c2cacf-4bca-415c-8f0c-2341ae026e55`. Anchor (footprint vertex-mean) [-122.3285419, 47.597918]. Eave 17.0 m, total 22.0 m.

## Evidence

S7: monumental reinforced concrete brick veneer terra-cotta cornices, two 3-story office wings; Photo p1 viewed station block pediment (King St tower behind excluded). Footprint 505 Union Station merged.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Merged footprint; train shed excluded.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
