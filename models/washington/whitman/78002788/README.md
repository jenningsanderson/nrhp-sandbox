---
nrhp_ref: '78002788'
nrhp_refs_all:
- '78002788'
name: Barron, J. C., Flour Mill
state: washington
county: Whitman
county_slug: whitman
city: Oakesdale
address: 1st and Jackson Sts.
gers_id: c0f4c31a-3726-4c7b-8396-d51554bd94ab
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -117.2420245
lat: 47.1301794
eave_height_m: 13.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002788
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Steam plant/warehouse wings as one mass fill 0.81; Crib construction approximated stone
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: head-house openings missing; added cupola/tower windows proxy, mill grid unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/78002788/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 78002788 — Barron, J. C., Flour Mill

1st and Jackson Sts., Oakesdale, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `c0f4c31a-3726-4c7b-8396-d51554bd94ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.2420245, 47.1301794); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Flour mill/elevator complex: crib elevator concrete foundation, small single-story gable head house centrally above roof west end containing conveyor, 1.5-story steam plant 40x50 ft south, warehouse; photo southeast: tall stone/concrete mill gable roof, head house, lower wings, small windows.

Photo status: Photos p.1 viewed: southeast view, tall mill, head house, wings.

Footprint: Overture 2026-12-16.0, 37.8 x 24.0 m UV plan, fill 0.81, area 737 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: head-house openings missing; added cupola/tower windows proxy, mill grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Steam plant/warehouse wings as one mass fill 0.81
- Crib construction approximated stone
