---
nrhp_ref: '83003343'
nrhp_refs_all:
- '83003343'
name: Pickering Farm
state: washington
county: King
county_slug: king
city: Issaquah
address: 21809 SE 56th St.
gers_id: 058353ff-4601-4b90-a7a0-af5d62f04697
status: finished
publishable: true
held_reason: null
lon: -122.0504887
lat: 47.5476284
eave_height_m: 6.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003343
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint wrong fit low; farmhouse/other barns excluded.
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

# 83003343 — Pickering Farm

21809 SE 56th St., Issaquah, King County, Washington.

Status **finished**. GERS `058353ff-4601-4b90-a7a0-af5d62f04697`. Anchor (footprint vertex-mean) [-122.0504887, 47.5476284]. Eave 6.0 m, total 10.0 m.

## Evidence

S7: Pickering Farm barns: original gable barn c1890, 1906 cow barn low gable, wood shingles, cupola cross-gable round-arch louvered openings; Photo p1 distant farm. Footprint is Costco office, barn centred anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint wrong fit low; farmhouse/other barns excluded.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
