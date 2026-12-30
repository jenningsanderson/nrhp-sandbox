---
nrhp_ref: '80004001'
nrhp_refs_all:
- '80004001'
name: De La Mar Apartments
state: washington
county: King
county_slug: king
city: Seattle
address: 115 W. Olympic Pl.
gers_id: 2c9ddd32-5109-44c7-8945-12bf506b7ffa
status: finished
publishable: true
held_reason: null
lon: -122.3589309
lat: 47.6264846
eave_height_m: 16.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004001.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004001.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004001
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
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 80004001 — De La Mar Apartments

115 W. Olympic Pl., Seattle, King County, Washington.

Status **finished**. GERS `2c9ddd32-5109-44c7-8945-12bf506b7ffa`. Anchor (footprint vertex-mean) [-122.3589309, 47.6264846]. Eave 16.0 m, total 18.0 m.

## Evidence

S7: U-shaped yellow-brick neo-classic apartment block, rusticated terra-cotta base, ivory pilasters 3 stories, pedimented main windows, Doric entablature+balustrade, courtyard; Photo p1 viewed: ornate U block on slope.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Terra-cotta ornament simplified to belt/cornice; slope simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.5. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
