---
nrhp_ref: '100002405'
nrhp_refs_all:
- '100002405'
name: Hulbert, Edward & Laura, House
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Aberdeen
address: 807 N M St.
gers_id: c3fd1cec-b61a-4ce8-ab50-d8ce70ad1154
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -123.8280089
lat: 46.9779268
eave_height_m: 8.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002405
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; Footprint fill 0.70; Octagonal hall interior not modelled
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
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: tower windows missing; added tower windows, Queen Anne rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/100002405/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100002405 — Hulbert, Edward & Laura, House

807 N M St., Aberdeen, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `c3fd1cec-b61a-4ce8-ab50-d8ce70ad1154`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8280089, 46.9779268); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Queen Anne Free Classic house granite foundation weatherboard asphalt roof, octagonal reception hall, bay windows/turret curved radiator, southeast turret bays, basement; inferred 2.5-story turret house from S7.

Photo status: Photos PDF not digitized; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 24.8 x 21.8 m UV plan, fill 0.70, area 381 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: tower windows missing; added tower windows, Queen Anne rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Photos not digitized
- Footprint fill 0.70
- Octagonal hall interior not modelled
