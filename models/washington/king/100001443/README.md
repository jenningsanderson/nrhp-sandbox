---
nrhp_ref: '100001443'
nrhp_refs_all:
- '100001443'
name: Colonnade Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 107 Pine St.
gers_id: 94fb08c3-d589-48da-9ae1-f2482f697ae2
status: finished
publishable: true
held_reason: null
lon: -122.3403712
lat: 47.6096895
eave_height_m: 16.0
total_height_m: 18.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001443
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
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 3.0
  mean: 3.1
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 100001443 — Colonnade Hotel

107 Pine St., Seattle, King County, Washington.

Status **finished**. GERS `94fb08c3-d589-48da-9ae1-f2482f697ae2`. Anchor (footprint vertex-mean) [-122.3403712, 47.6096895]. Eave 16.0 m, total 18.7 m.

## Evidence

S7: 1900 Classical Revival 4-story red brick hotel, Flemish bond, site 111x113ft, brick/stone, asphalt roof; Photos not digitized — text-only.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; footprint fill 0.57, plan simplified.

## Judge / review summary

Scores massing 3.5, openings 3.0, features 3.0, materials 3.0, footprint fit 3.0, mean 3.1. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
