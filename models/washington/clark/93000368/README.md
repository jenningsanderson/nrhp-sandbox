---
nrhp_ref: '93000368'
nrhp_refs_all:
- '93000368'
name: Roffler, John, House
state: washington
county: Clark
county_slug: clark
city: Camas
address: 1437 NE. Everett St.
gers_id: f644bc4f-a542-4312-939e-657ad5fae95b
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.4058723
lat: 45.5904779
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000368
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
  footprint_mismatch: L-plan wings in footprint polygon fill 0.77; Cutaway bays simplified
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: turret windows missing; added tower windows, porch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/93000368/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 93000368 — Roffler, John, House

1437 NE. Everett St., Camas, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `f644bc4f-a542-4312-939e-657ad5fae95b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4058723, 45.5904779); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Queen Anne two-story wood frame, L wings, open porch wraps facade between wings sheltering square entry bay, engaged turret rises through eaves above roof, drop siding first story/shingles upper, brick chimney at wing juncture, cutaway/box bays tall double-hung windows.

Photo status: Photos p.1 viewed: looking SW, conical turret centre, gable wings, wraparound porch.

Footprint: Overture 2026-12-16.0, 11.3 x 11.8 m UV plan, fill 0.77, area 103 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: turret windows missing; added tower windows, porch rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- L-plan wings in footprint polygon fill 0.77
- Cutaway bays simplified
