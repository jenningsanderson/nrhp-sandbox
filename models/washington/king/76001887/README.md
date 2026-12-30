---
nrhp_ref: '76001887'
nrhp_refs_all:
- '76001887'
name: Hill, Samuel, House
state: washington
county: King
county_slug: king
city: Seattle
address: 814 E. Highland Dr.
gers_id: eb45257a-cda2-4f08-a8cc-a23b7e034ca2
status: finished
publishable: true
held_reason: null
lon: -122.3215686
lat: 47.6306487
eave_height_m: 10.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001887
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

# 76001887 — Hill, Samuel, House

814 E. Highland Dr., Seattle, King County, Washington.

Status **finished**. GERS `eb45257a-cda2-4f08-a8cc-a23b7e034ca2`. Anchor (footprint vertex-mean) [-122.3215686, 47.6306487]. Eave 10.0 m, total 11.5 m.

## Evidence

S7: 2-story reinforced concrete house+high basement, square 50x50ft, classical gate posts/wall; Photo p1 viewed: concrete palazzo, flat roof balustrade, regular windows, entry porch.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Gate/driveway excluded.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.4. Render vs photo/text: identity reads, detail simplified in gaps. Ships noted.

Largest fix: Largest discrepancy in gaps; later round if re-judged below bar.
