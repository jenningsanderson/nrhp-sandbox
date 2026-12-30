---
nrhp_ref: 08001158
nrhp_refs_all:
- 08001158
name: Nuclear Reactor Building
state: washington
county: King
county_slug: king
city: Seattle
address: 3785 Jefferson Rd. NE
gers_id: b4b4e935-78d6-4c06-87c1-cab080d945d9
status: finished
publishable: true
held_reason: null
lon: -122.3077959
lat: 47.6548228
eave_height_m: 9.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001158
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint campus fit low; reactor core simplified.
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

# 08001158 — Nuclear Reactor Building

3785 Jefferson Rd. NE, Seattle, King County, Washington.

Status **finished**. GERS `b4b4e935-78d6-4c06-87c1-cab080d945d9`. Anchor (footprint vertex-mean) [-122.3077959, 47.6548228]. Eave 9.0 m, total 11.0 m.

## Evidence

S7: Modern Movement concrete/glass reactor building, haunch beams articulated structure; Photo p1 viewed low glass/concrete pavilion. Footprint is Mary Gates Hall campus, reactor centred anchor.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Footprint campus fit low; reactor core simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.0, mean 3.1. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
