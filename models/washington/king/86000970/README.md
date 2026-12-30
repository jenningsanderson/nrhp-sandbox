---
nrhp_ref: '86000970'
nrhp_refs_all:
- '86000970'
name: Showboat Theatre
state: washington
county: King
county_slug: king
city: Seattle
address: University of Washington, 1705 N.E. Pacific St.
gers_id: 3f983036-8fed-49b0-a208-1849e919b4f7
status: finished
publishable: true
held_reason: null
lon: -122.310147
lat: 47.6508373
eave_height_m: 12.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000970.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000970.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000970
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint wrong fit low; decks/railings simplified.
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

# 86000970 — Showboat Theatre

University of Washington, 1705 N.E. Pacific St., Seattle, King County, Washington.

Status **finished**. GERS `3f983036-8fed-49b0-a208-1849e919b4f7`. Anchor (footprint vertex-mean) [-122.310147, 47.6508373]. Eave 12.0 m, total 15.0 m.

## Evidence

S7: frame Mississippi showboat theatre on concrete pilings Lake Union, main section 1 story 95ft x24.5ft; Photo p1 viewed tall stage house + long hull decks. Footprint Magnuson campus wrong, plan centred anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint wrong fit low; decks/railings simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
