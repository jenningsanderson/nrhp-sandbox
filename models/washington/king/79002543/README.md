---
nrhp_ref: '79002543'
nrhp_refs_all:
- '79002543'
name: U.S. Marine Hospital
state: washington
county: King
county_slug: king
city: Seattle
address: 1131 14th Ave., S.
gers_id: b77bb692-1a07-4be2-a6d5-8e5db9efd684
status: finished
publishable: true
held_reason: null
lon: -122.315136
lat: 47.5790693
eave_height_m: 36.0
total_height_m: 42.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002543
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint wrong fit low; auxiliaries excluded.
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

# 79002543 — U.S. Marine Hospital

1131 14th Ave., S., Seattle, King County, Washington.

Status **finished**. GERS `b77bb692-1a07-4be2-a6d5-8e5db9efd684`. Anchor (footprint vertex-mean) [-122.315136, 47.5790693]. Eave 36.0 m, total 42.0 m.

## Evidence

S7: Modernistic Marine Hospital main hospital + six auxiliary quarters; Photo p1 aerial tall central hospital wings. Footprint provisional dist 1694m wrong, hospital centred anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint wrong fit low; auxiliaries excluded.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
