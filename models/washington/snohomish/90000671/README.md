---
nrhp_ref: '90000671'
nrhp_refs_all:
- '90000671'
name: Floral Hall
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: Forest Park
gers_id: 05dd446a-4e48-4016-af36-06c137286995
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.2198754
lat: 47.9587166
eave_height_m: 4.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000671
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
  footprint_mismatch: Log coursing as stone texture approximation; West enclosed veranda simplified; Interior hall
    not modelled
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint_fit: 3.5
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.0
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 3.5, mean 3.40;
    largest fix: veranda rail missing; added rail/balusters along front, log bay rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/90000671/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 90000671 — Floral Hall

Forest Park, Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `05dd446a-4e48-4016-af36-06c137286995`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2198754, 47.9587166); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story Rustic timber/log hall, rectangular ~76x51 ft, concrete foundation, wood shake roof, 12 ft deep veranda north and west (west enclosed), large gabled hall volume.

Photo status: Photos p.1 viewed: long low log hall, broad gable roof, veranda posts, south side.

Footprint: Overture 2026-12-16.0, 28.4 x 25.0 m UV plan, fill 0.92, area 655 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda rail missing; added rail/balusters along front, log bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.5, materials 3.0, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 3.5, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Log coursing as stone texture approximation
- West enclosed veranda simplified
- Interior hall not modelled
