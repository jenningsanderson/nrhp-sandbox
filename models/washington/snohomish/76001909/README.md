---
nrhp_ref: '76001909'
nrhp_refs_all:
- '76001909'
name: U.S. Post Office and Customshouse
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 3006 Colby Ave.
gers_id: a6c7de7a-c4b9-4784-8245-2519ef6d1b1f
status: finished
publishable: true
held_reason: null
lon: -122.2090387
lat: 47.9775265
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001909
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Single-story wings roofed at main eave in footprint polygon; Stone ornament simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: colonnade/pilaster rhythm missing; added bay pilasters, window grid unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/76001909/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 76001909 — U.S. Post Office and Customshouse

3006 Colby Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `a6c7de7a-c4b9-4784-8245-2519ef6d1b1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2090387, 47.9775265); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Federal Building/post office rectangular 132 ft, reinforced concrete, Wilkeson white sandstone facing, Index granite base, full basement, two-story main block set off by single-story end wings with classical entablatures, linteled windows in recessed panels keystone to watertable. Photo: colonnaded central block, flat roof.

Photo status: Photos p.1 viewed: east facade from Colby, central colonnade, wings, stone walls.

Footprint: Overture 2026-12-16.0, 40.1 x 24.0 m UV plan, fill 1.00, area 960 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: colonnade/pilaster rhythm missing; added bay pilasters, window grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Single-story wings roofed at main eave in footprint polygon
- Stone ornament simplified
