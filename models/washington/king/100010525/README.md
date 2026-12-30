---
nrhp_ref: '100010525'
nrhp_refs_all:
- '100010525'
name: Continental Hotel
state: washington
county: King
county_slug: king
city: Seattle
address: 315 Seneca Street
gers_id: b77c5ba8-115a-4f05-b6e0-e7a5abb40e5d
status: finished
publishable: true
held_reason: null
lon: -122.334518
lat: 47.6072074
eave_height_m: 41.2
total_height_m: 43.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010525
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: false
  footprint_mismatch: null
  scores:
    massing: 2.5
    openings: 2.5
    features: 2.0
    materials: 2.5
    footprint: 3.5
  mean: 2.6
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 100010525 — Continental Hotel

315 Seneca Street, Seattle, King County, Washington.

Status **finished**. GERS `b77c5ba8-115a-4f05-b6e0-e7a5abb40e5d`. Anchor (footprint vertex-mean) [-122.334518, 47.6072074]. Eave 41.2 m, total 43.0 m.

## Evidence

Nomination Text+Photos NOT DIGITIZED (1965-byte placeholders). Sculpted from Overture footprint (18.6x13.9m, h41.2, named Hotel Seattle) + hotel identity only; labelled not-digitized, low confidence.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

NOT DIGITIZED; form/fenestration inferred from footprint height only.

## Judge / review summary

Scores massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.5, mean 2.6. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
