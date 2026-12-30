---
nrhp_ref: '100004328'
nrhp_refs_all:
- '100004328'
name: Northern Pacific Railway Depot - Pullman
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: 330 N. Grand Ave.
gers_id: 26278455-0894-4845-bf3f-bb6a8c67dc79
status: finished
publishable: true
held_reason: null
lon: -117.1793664
lat: 46.731511
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004328
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; Central gable simplified tower mass; Platform paving not modelled
  gaps_count: 3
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: central gable/tower windows missing; added tower windows, depot rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/100004328/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100004328 — Northern Pacific Railway Depot - Pullman

330 N. Grand Ave., Pullman, Whitman County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `26278455-0894-4845-bf3f-bb6a8c67dc79`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1793664, 46.7315110); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Flemish Revival brick depot 178 ft long 39 ft wide, sandstone foundation/platform, central gabled section raised half story cast stone parapets/stair-step gable windows, south covered platform hip roof square columns, north baggage/freight hip roof, operator bay window, 1/1 sash transoms.

Photo status: Photos PDF not digitized; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 56.1 x 13.6 m UV plan, fill 0.79, area 606 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central gable/tower windows missing; added tower windows, depot rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- Central gable simplified tower mass
- Platform paving not modelled
