---
nrhp_ref: '10001105'
nrhp_refs_all:
- '10001105'
name: First Methodist Episcopal Church
state: washington
county: King
county_slug: king
city: Seattle
address: 801 Fifth Ave
gers_id: 20305455-758c-4cf8-8e13-96b0ea742f8d
status: finished
publishable: true
held_reason: null
lon: -122.3311438
lat: 47.6052215
eave_height_m: 16.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001105
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Text-only; footprint is modern tower, fit low; dome/columns
    inferred Beaux Arts.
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

# 10001105 — First Methodist Episcopal Church

801 Fifth Ave, Seattle, King County, Washington.

Status **finished**. GERS `20305455-758c-4cf8-8e13-96b0ea742f8d`. Anchor (footprint vertex-mean) [-122.3311438, 47.6052215]. Eave 16.0 m, total 26.0 m.

## Evidence

S7: Beaux Arts Classicism brick/terra-cotta church (First Methodist, now in F5 Tower site); Photos not digitized. Matched footprint is F5 Tower h201, church form from text identity centred on anchor, footprint fit low.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; footprint is modern tower, fit low; dome/columns inferred Beaux Arts.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
