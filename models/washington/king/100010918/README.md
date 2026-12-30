---
nrhp_ref: '100010918'
nrhp_refs_all:
- '100010918'
name: Federal Office Building
state: washington
county: King
county_slug: king
city: Seattle
address: 915 Second Avenue
gers_id: fb11aa44-77ae-47a6-bbc5-41b6177d164f
status: finished
publishable: true
held_reason: null
lon: -122.3353964
lat: 47.6046204
eave_height_m: 149.0
total_height_m: 152.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010918.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010918.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010918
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
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 100010918 — Federal Office Building

915 Second Avenue, Seattle, King County, Washington.

Status **finished**. GERS `fb11aa44-77ae-47a6-bbc5-41b6177d164f`. Anchor (footprint vertex-mean) [-122.3353964, 47.6046204]. Eave 149.0 m, total 152.0 m.

## Evidence

Nomination Text+Photos NOT DIGITIZED. Overture footprint named Henry M. Jackson Federal Building, h149m; tower massing from footprint+height only, labelled not-digitized low confidence.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

NOT DIGITIZED; fenestration inferred grid.

## Judge / review summary

Scores massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.5, mean 2.6. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
