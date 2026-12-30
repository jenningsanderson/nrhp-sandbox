---
nrhp_ref: '90001604'
nrhp_refs_all:
- '90001604'
name: Green Park School
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 1105 Isaacs Ave.
gers_id: 6a652a63-61d8-4924-b355-aea36f8b797e
status: held
publishable: false
held_reason: 'Footprint fit 2.0: campus-scale footprint; ships held pending historic-block rematch.'
lon: -118.3225962
lat: 46.0742721
eave_height_m: 11.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001604
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.0: campus-scale footprint; ships held pending historic-block rematch.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Campus footprint 4192 m2 includes additions/grounds; Cross-gable/H plan simplified
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10;
    largest fix: central bay pilasters missing; added pilasters, H-plan grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/90001604/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90001604 — Green Park School

1105 Isaacs Ave., Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `6a652a63-61d8-4924-b355-aea36f8b797e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3225962, 46.0742721); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Renaissance Revival school 2.5-story 1905 H plan, sandstone/brick, steep double cross-gable roof shaped/stepped parapets, four chimneys, bay setbacks central entrance graduated recession arched alcove, later single-story addition/outbuildings/fire escapes.

Photo status: Photos p.1 viewed: main facade south, cross gables, arched windows/entry, stone/brick.

Footprint: Overture 2026-12-16.0, 112.6 x 53.4 m UV plan, fill 0.70, area 4192 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central bay pilasters missing; added pilasters, H-plan grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: campus-scale footprint; ships held pending historic-block rematch.

## Gaps / inferred / unseen

- Campus footprint 4192 m2 includes additions/grounds
- Cross-gable/H plan simplified
