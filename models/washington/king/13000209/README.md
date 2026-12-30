---
nrhp_ref: '13000209'
nrhp_refs_all:
- '13000209'
name: Supply Laundry Building
state: washington
county: King
county_slug: king
city: Seattle
address: 1265 Republican St.
gers_id: 9c9c130b-49c0-410d-b5e5-79fe103ad04f
status: finished
publishable: true
held_reason: null
lon: -122.3308185
lat: 47.6227904
eave_height_m: 11.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000209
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

# 13000209 — Supply Laundry Building

1265 Republican St., Seattle, King County, Washington.

Status **finished**. GERS `9c9c130b-49c0-410d-b5e5-79fe103ad04f`. Anchor (footprint vertex-mean) [-122.3308185, 47.6227904]. Eave 11.0 m, total 12.6 m.

## Evidence

S7: L-shaped brick industrial 9 bays east 7 north, bearing brick post-beam, buttresses, triple segmental-arch windows circular openings; Photos not digitized — text-only.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; L plan simplified wings.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
