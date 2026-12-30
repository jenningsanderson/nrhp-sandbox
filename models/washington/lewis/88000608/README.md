---
nrhp_ref: '88000608'
nrhp_refs_all:
- '88000608'
name: Centralia Union Depot
state: washington
county: Lewis
county_slug: lewis
city: Centralia
address: 210 Railroad St.
gers_id: 67e4b4f8-4d9f-40d2-b2c9-0a4cf9a59ecf
status: finished
publishable: true
held_reason: null
lon: -122.9533694
lat: 46.7174544
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000608
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Annexes/terminal as one mass; Flared eaves simplified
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: central pavilion windows missing; added tower windows, depot rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/88000608/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 88000608 — Centralia Union Depot

210 Railroad St., Centralia, Lewis County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `67e4b4f8-4d9f-40d2-b2c9-0a4cf9a59ecf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9533694, 46.7174544); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Union depot concrete foundation Tenino sandstone base pressed brick, massive hip/gable roof flared overhanging eaves, central two-story cross-gabled pavilion 1.5 stories above perpendicular main roof, one-story side-gable terminal 160x40 ft ticket/waiting/baggage, hip annexes 60x30 ft.

Photo status: Photos p.1 viewed: looking SW, long depot, central pavilion, hip/gable roofs.

Footprint: Overture 2026-12-16.0, 76.5 x 34.6 m UV plan, fill 0.89, area 2351 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central pavilion windows missing; added tower windows, depot rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Annexes/terminal as one mass
- Flared eaves simplified
