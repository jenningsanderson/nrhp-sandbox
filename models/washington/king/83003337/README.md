---
nrhp_ref: '83003337'
nrhp_refs_all:
- '83003337'
name: Dockton Hotel
state: washington
county: King
county_slug: king
city: Dockton
address: SW 260th St. and 99th Ave. SW
gers_id: ae95cb37-63e0-4326-8299-cab09336628e
status: finished
publishable: true
held_reason: null
lon: -122.4616048
lat: 47.3716578
eave_height_m: 7.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003337
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.0
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render (or bounds for large models) vs photo/text: identity reads,
    detail simplified in gaps. Ships noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 83003337 — Dockton Hotel

SW 260th St. and 99th Ave. SW, Dockton, King County, Washington.

Status **finished**. GERS `ae95cb37-63e0-4326-8299-cab09336628e`. Anchor (footprint vertex-mean) [-122.4616048, 47.3716578]. Eave 7.5 m, total 10.5 m.

## Evidence

S7: 2.5-story wood hotel 33x90ft, hipped roof black asphalt shingles, deep brown, open porch across central facade on 4 pillars with hipped/gabled porch roof; Photo p1 viewed.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Match provisional dist 105m; dormers simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.4. Render (or bounds for large models) vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
