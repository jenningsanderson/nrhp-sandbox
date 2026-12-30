---
nrhp_ref: '85001941'
nrhp_refs_all:
- '85001941'
name: Guiry and Schillestad Building
state: washington
county: King
county_slug: king
city: Seattle
address: 2101--2111 1st Ave.
gers_id: 09838ab0-1566-40fb-8c2f-0bd496a2b090
status: finished
publishable: true
held_reason: null
lon: -122.3443952
lat: 47.6117526
eave_height_m: 17.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001941
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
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

# 85001941 — Guiry and Schillestad Building

2101--2111 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `09838ab0-1566-40fb-8c2f-0bd496a2b090`. Anchor (footprint vertex-mean) [-122.3443952, 47.6117526]. Eave 17.0 m, total 19.0 m.

## Evidence

S7: two adjacent 4-story dark red brick buildings, large double-hung windows cast stone headers, sheet-metal/corbels cornice, blind arches framing window pairs, storefront pilasters; Photo p1 viewed.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Two buildings as one matched block; provisional match.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
