---
nrhp_ref: '95000187'
nrhp_refs_all:
- '95000187'
name: Sorenson House
state: washington
county: King
county_slug: king
city: Bothell
address: 10011 W. Riverside Dr.
gers_id: 896d867a-f6eb-403e-bbd3-5c1595b0deb8
status: finished
publishable: true
held_reason: null
lon: -122.2070364
lat: 47.7560273
eave_height_m: 4.5
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000187
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint wrong fit low.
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

# 95000187 — Sorenson House

10011 W. Riverside Dr., Bothell, King County, Washington.

Status **finished**. GERS `896d867a-f6eb-403e-bbd3-5c1595b0deb8`. Anchor (footprint vertex-mean) [-122.2070364, 47.7560273]. Eave 4.5 m, total 8.0 m.

## Evidence

S7: Craftsman single dwelling concrete foundation asphalt shingle brick; Photo p1 eave brackets detail. Footprint Chateau apartments wrong, house centred anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint wrong fit low.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
