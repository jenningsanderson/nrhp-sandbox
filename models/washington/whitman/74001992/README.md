---
nrhp_ref: '74001992'
nrhp_refs_all:
- '74001992'
name: McCroskey, R. C., House
state: washington
county: Whitman
county_slug: whitman
city: Garfield
address: 4th and Manring Sts.
gers_id: ecaeac5a-4877-4af7-8b82-a9571d2ad0f0
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -117.1431066
lat: 47.0127262
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001992
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Multiple roof forms simplified hip; Rear wing/porches in footprint polygon
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30;
    largest fix: porch rail missing; added rail, classical rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/74001992/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 74001992 — McCroskey, R. C., House

4th and Manring Sts., Garfield, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `ecaeac5a-4877-4af7-8b82-a9571d2ad0f0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1431066, 47.0127262); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: House main 59x34 ft, porches SE/south, rear wing 16x24 ft, stone/concrete foundation, 4-inch clapboard mouldings, truncated hip/gable/three-quarter hip roof forms, hipped dormer, bay window leaded glass, Tuscan porch columns, classical revival trim.

Photo status: Photos p.1 viewed: west/east facades to SW, clapboard house, porches, hip/gable roofs, chimneys.

Footprint: Overture 2026-12-16.0, 32.0 x 11.2 m UV plan, fill 0.82, area 295 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, classical rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Multiple roof forms simplified hip
- Rear wing/porches in footprint polygon
