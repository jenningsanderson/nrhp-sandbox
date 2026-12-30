---
nrhp_ref: '81000593'
nrhp_refs_all:
- '81000593'
name: Dixie High School
state: washington
county: Walla Walla
county_slug: walla_walla
city: Dixie
address: Off U.S. 410
gers_id: 282c1c45-897f-4e6f-805d-c97264536c53
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -118.1496941
lat: 46.1418425
eave_height_m: 9.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000593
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
  footprint_mismatch: Footprint fill 0.76 wings; Dark brick detailing simplified bands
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
    largest fix: entrance arch band emphasis added; classroom grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/81000593/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 81000593 — Dixie High School

Off U.S. 410, Dixie, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `282c1c45-897f-4e6f-805d-c97264536c53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.1496941, 46.1418425); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: School partial daylight concrete basement, two stories buff brick dark brown detailing, stucco/dark brick arch entrance surround; photo south view: 2.5-story brick school hip roof, central gable/entry, regular windows, chimneys.

Photo status: Photos p.1 viewed: south view, brick school, hip roof.

Footprint: Overture 2026-12-16.0, 32.1 x 25.0 m UV plan, fill 0.76, area 615 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance arch band emphasis added; classroom grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint fill 0.76 wings
- Dark brick detailing simplified bands
