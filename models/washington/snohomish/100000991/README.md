---
nrhp_ref: '100000991'
nrhp_refs_all:
- '100000991'
name: Fratt, Charles and Idalia, House
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 1725 Grand Ave.
gers_id: 3acf0778-0806-4b1f-927b-19bbb665c342
status: finished
publishable: true
held_reason: null
lon: -122.2121181
lat: 47.9941914
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000991
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; Shingle flare/balcony simplified; Carriage house not modelled (matched
    house only)
  gaps_count: 3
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
    largest fix: porch balcony rail missing; added rail at porch edge, window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/100000991/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100000991 — Fratt, Charles and Idalia, House

1725 Grand Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `3acf0778-0806-4b1f-927b-19bbb665c342`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2121181, 47.9941914); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Large 2.5-story Shingle Style rectangular house, full basement, medium side-gable wood-shingle roof, cast concrete block foundation, weatherboard/shingle walls, porch with second-floor balcony, chamfered bay corners, rear porch; carriage house separate.

Photo status: Photos PDF not digitized; text-only label, S7 used, not photo-reviewed.

Footprint: Overture 2026-12-16.0, 22.6 x 15.6 m UV plan, fill 0.80, area 282 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch balcony rail missing; added rail at porch edge, window rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- Shingle flare/balcony simplified
- Carriage house not modelled (matched house only)
