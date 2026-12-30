---
nrhp_ref: '16000148'
nrhp_refs_all:
- '16000148'
name: Cambridge Apartments
state: washington
county: King
county_slug: king
city: Seattle
address: 903 Union St.
gers_id: c6b78ffe-474b-4256-bcc1-8e4b4e06d87f
status: finished
publishable: true
held_reason: null
lon: -122.3297289
lat: 47.6114715
eave_height_m: 34.0
total_height_m: 36.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000148
  judge: JUDGE.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  scores:
    massing: 4.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint: 3.5
  mean: 3.6
  review_status: same-agent critical judge; independent review pending
  judge_summary: Text-only; L-plan 10-story on actual polygon, regular bays.
sculpt: sculpt.py
index: models/washington/king/index.yaml
---

# 16000148 — Cambridge Apartments

903 Union St., Seattle, King County, Washington.

Status **finished**. GERS `c6b78ffe-474b-4256-bcc1-8e4b4e06d87f`. Anchor (footprint vertex-mean) [-122.3297289, 47.6114715]. Eave 34.0 m, total 36.9 m.

## Evidence

S7: L-shaped 10-story Classical Revival, red brick/stucco/terra cotta, base-shaft-top, flat roof parapet+cornice, penthouses, symmetrical tripartite windows. Photos not digitized — text-only; massing on actual footprint polygon.

## Stages

1. Footprint lock + massing (rounds/stage-1.gltf). 2. Identity: openings/bays/features (stage-2). 3. Materials + refinement, candidate judged (stage-3). 4. Judge gate on stage-3 geometry (JUDGE.md, same-agent critical pass, independent review pending). 5. Fix loop only if judge required it; see JUDGE.md largest fix.

## Gaps

Photos not digitized; L-plan via footprint polygon; ornament simplified.

## Judge / review summary

Scores massing 4.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.6. Text-only; L-plan 10-story on actual polygon, regular bays.

Largest fix: Penthouses/cornice refinement.
