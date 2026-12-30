---
nrhp_ref: '10001018'
nrhp_refs_all:
- '10001018'
name: Washington Hall
state: washington
county: King
county_slug: king
city: Seattle
address: 153 14th Ave
gers_id: 8a2131c5-8fb9-4a6f-bc3e-454ae96d4f3a
status: finished
publishable: true
held_reason: null
lon: -122.315503
lat: 47.6049672
eave_height_m: 11.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001018
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Text-only; footprint wrong fit low.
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

# 10001018 — Washington Hall

153 14th Ave, Seattle, King County, Washington.

Status **finished**. GERS `8a2131c5-8fb9-4a6f-bc3e-454ae96d4f3a`. Anchor (footprint vertex-mean) [-122.315503, 47.6049672]. Eave 11.0 m, total 15.0 m.

## Evidence

S7: Mission/Spanish Colonial Revival brick meeting hall concrete foundation; Photos not digitized — text-only. Footprint juvenile detention campus wrong, hall centred anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; footprint wrong fit low.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
