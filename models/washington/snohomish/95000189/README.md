---
nrhp_ref: '95000189'
nrhp_refs_all:
- '95000189'
name: Bates--Tanner Farm
state: washington
county: Snohomish
county_slug: snohomish
city: Bothell
address: 3420 240th St. SE
gers_id: 804a6ffc-1473-4e23-9013-a10396ab163d
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.1862715
lat: 47.7803556
eave_height_m: 3.7
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000189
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
  footprint_mismatch: Barn/garage/well not modelled (matched house only); Porch gable truss simplified to shed porch
    roof + brackets; Colours from B&W photo + clapboard text
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: porch rail/balusters and side railings were missing against photo/S7; added rail without changing
    window rhythm.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/95000189/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 95000189 — Bates--Tanner Farm

3420 240th St. SE, Bothell, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `804a6ffc-1473-4e23-9013-a10396ab163d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.1862715, 47.7803556); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: 1.5-story Craftsman farmhouse, moderate side-gable roof, knee braces, clapboard, cottage double-hung windows, front-gable porch on square columns with brick bases, exposed west brick chimney + interior north chimney; barn/garage separate, matched footprint sculpted as house only.

Photo status: Photos p.1 viewed: partial south front, porch centre-left, gable dormer/roof, chimney; caption south facade looking north.

Footprint: Overture 2026-12-16.0, 15.1 x 12.8 m UV plan, fill 0.82, area 160 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail/balusters and side railings were missing against photo/S7; added rail without changing window rhythm.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Barn/garage/well not modelled (matched house only)
- Porch gable truss simplified to shed porch roof + brackets
- Colours from B&W photo + clapboard text
