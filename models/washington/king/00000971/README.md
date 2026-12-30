---
nrhp_ref: 00000971
nrhp_refs_all:
- 00000971
name: Vashon Hardware Store
state: washington
county: King
county_slug: king
city: Vashon
address: 17601 99th Ave. SW
gers_id: d2e8953e-2e9d-4e95-9031-f5872f612ed2
status: finished
publishable: true
held_reason: null
lon: -122.46072
lat: 47.4470976
eave_height_m: 5.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000971.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000971.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000971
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

# 00000971 — Vashon Hardware Store

17601 99th Ave. SW, Vashon, King County, Washington.

Status **finished**. GERS `d2e8953e-2e9d-4e95-9031-f5872f612ed2`. Anchor (footprint vertex-mean) [-122.46072, 47.4470976]. Eave 5.0 m, total 8.2 m.

## Evidence

S7: two connected wood-frame store structures concrete, 1.5-story principal 40x125ft gable, smaller 16x40ft south wing; Photo p1 street view low store.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint smaller than S7 dims.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
