---
nrhp_ref: '13000017'
nrhp_refs_all:
- '13000017'
name: Colman Automotive Building
state: washington
county: King
county_slug: king
city: Seattle
address: 401 E. Pine St.
gers_id: d65efe38-a45e-468a-ab00-ad23882c2a7a
status: finished
publishable: true
held_reason: null
lon: -122.3264694
lat: 47.6149881
eave_height_m: 11.5
total_height_m: 13.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000017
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
    materials: 3.0
    footprint: 4.0
  mean: 3.4
  review_status: same-agent critical judge; independent review pending
  judge_summary: 'Render vs photo/text: massing and identity read; detail simplified
    as noted in gaps. Ships with quality noted.'
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 13000017 — Colman Automotive Building

401 E. Pine St., Seattle, King County, Washington.

Status **finished**. GERS `d65efe38-a45e-468a-ab00-ad23882c2a7a`. Anchor (footprint vertex-mean) [-122.3264694, 47.6149881]. Eave 11.5 m, total 13.1 m.

## Evidence

S7: 1915-16 Commercial Style auto building, 107x92ft, concrete/brick/cast iron, 2-story brick piers, monumental 2-story openings, entablature; Photos not digitized in cache (22KB) — text-only.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Text-only; cast-iron detail simplified.

## Judge / review summary

Scores massing 3.5, openings 3.5, features 3.0, materials 3.0, footprint fit 4.0, mean 3.4. Render vs photo/text: massing and identity read; detail simplified as noted in gaps. Ships with quality noted.

Largest fix: Largest remaining discrepancy is in gaps; fix in a later round if re-judged below bar.
