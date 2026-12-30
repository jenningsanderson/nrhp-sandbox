---
nrhp_ref: '78002754'
nrhp_refs_all:
- '78002754'
name: Nippon Kan
state: washington
county: King
county_slug: king
city: Seattle
address: 622 S. Washington St.
gers_id: 0b1a8561-c0f3-492c-8021-d5c07f9494f2
status: finished
publishable: true
held_reason: null
lon: -122.3253922
lat: 47.6011098
eave_height_m: 16.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002754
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

# 78002754 — Nippon Kan

622 S. Washington St., Seattle, King County, Washington.

Status **finished**. GERS `0b1a8561-c0f3-492c-8021-d5c07f9494f2`. Anchor (footprint vertex-mean) [-122.3253922, 47.6011098]. Eave 16.0 m, total 18.0 m.

## Evidence

S7: 3.5-story brick theatre/hotel, theatre 60x80ft 20ft ceiling hanamichi, large round-arched theatre windows, storefronts; Photo p1 viewed Astor Hotel brick block.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Theatre interior omitted.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
