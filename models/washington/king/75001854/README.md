---
nrhp_ref: '75001854'
nrhp_refs_all:
- '75001854'
name: Coliseum Theater
state: washington
county: King
county_slug: king
city: Seattle
address: 5th Ave. and Pike St.
gers_id: 9c9a0987-e586-4624-9bb1-7e1684e05a75
status: finished
publishable: true
held_reason: null
lon: -122.3355186
lat: 47.6109889
eave_height_m: 16.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001854.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001854.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001854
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

# 75001854 — Coliseum Theater

5th Ave. and Pike St., Seattle, King County, Washington.

Status **finished**. GERS `9c9a0987-e586-4624-9bb1-7e1684e05a75`. Anchor (footprint vertex-mean) [-122.3355186, 47.6109889]. Eave 16.0 m, total 19.0 m.

## Evidence

S7: 1916 Second Renaissance Revival movie palace by Priteca, exterior unaltered except marquee; Photo p1 viewed (night): ornate terra-cotta facade, huge arched entrance vault, domed centre, parapet.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Ornament/marquee simplified; auditorium volume plain.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.5. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
