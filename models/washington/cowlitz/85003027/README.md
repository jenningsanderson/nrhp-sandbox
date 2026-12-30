---
nrhp_ref: '85003027'
nrhp_refs_all:
- '85003027'
name: Longview Community Store
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 421 Twentieth Ave.
gers_id: e3e1af84-ef19-4ccf-84e8-3b1c731bfb1d
status: finished
publishable: true
held_reason: null
lon: -122.9526156
lat: 46.1245079
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003027
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Transverse gable orientation approximate; Sign lettering not fabricated
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: storefront transom row missing; added transoms, gable rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003027/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003027 — Longview Community Store

421 Twentieth Ave., Longview, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `e3e1af84-ef19-4ccf-84e8-3b1c731bfb1d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9526156, 46.1245079); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Community store/grocery: stucco building transverse gable, asymmetric concrete/stucco chimneys in ridge/end wall, storefront bays transomed/sidelighted windows, sign; photo east/north: steep gable roof, dormer-like upper windows, ground storefronts/awnings, chimneys.

Photo status: Photos p.1 viewed: east/north elevations, grocery storefront, steep roof, chimneys.

Footprint: Overture 2026-12-16.0, 23.4 x 16.3 m UV plan, fill 1.00, area 380 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: storefront transom row missing; added transoms, gable rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Transverse gable orientation approximate
- Sign lettering not fabricated
