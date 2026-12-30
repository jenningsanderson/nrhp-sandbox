---
nrhp_ref: '13000996'
nrhp_refs_all:
- '13000996'
name: Dose, Charles P. and Ida, House
state: washington
county: King
county_slug: king
city: Seattle
address: 2121 31st Ave., S.
gers_id: af50e50e-9efd-4027-bc50-e65236de033d
status: finished
publishable: true
held_reason: null
lon: -122.3150795
lat: 47.5838499
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000996
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Text-only; footprint fit low (provisional far match), ships
    noted.
  scores:
    massing: 3.0
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint: 2.0
  mean: 2.8
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 13000996 — Dose, Charles P. and Ida, House

2121 31st Ave., S., Seattle, King County, Washington.

Status **finished**. GERS `af50e50e-9efd-4027-bc50-e65236de033d`. Anchor (footprint vertex-mean) [-122.3150795, 47.5838499]. Eave 6.5 m, total 9.5 m.

## Evidence

S7: brick/stucco/wood residence above grade, concrete stairs/driveway; Photos not digitized — text-only. Index match provisional, dist 1549m, footprint identity doubtful.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; footprint fit low (provisional far match), ships noted.

## Judge / review summary

Scores massing 3.0, openings 3.0, features 3.0, materials 3.0, footprint fit 2.0, mean 2.8. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
