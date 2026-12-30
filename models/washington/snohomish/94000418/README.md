---
nrhp_ref: '94000418'
nrhp_refs_all:
- '94000418'
name: Winningham Farm
state: washington
county: Snohomish
county_slug: snohomish
city: Bothell
address: 3214 228th St. SE.
gers_id: 662589ee-7b12-4a60-8d98-ac5671c3e8ba
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -122.1841546
lat: 47.7908494
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000418
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Log coursing approximated; Rear porch simplified
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20;
    largest fix: porch rail missing; added rail, log rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/94000418/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 94000418 — Winningham Farm

3214 228th St. SE., Bothell, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `662589ee-7b12-4a60-8d98-ac5671c3e8ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.1841546, 47.7908494); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Rustic log house, concrete foundation, asphalt shingle gable roof, log walls with stone/wood, full-width shed porches front and rear in Southern tradition, cottage entrance door; accessory buildings excluded.

Photo status: Photos p.1 viewed: northwest view, low log house, full porch, stone chimneys, gable roof.

Footprint: Overture 2026-12-16.0, 15.2 x 13.1 m UV plan, fill 1.00, area 200 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, log rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.0, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Log coursing approximated
- Rear porch simplified
