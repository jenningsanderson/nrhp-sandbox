---
nrhp_ref: '100008454'
nrhp_refs_all:
- '100008454'
name: Northrop Primary School
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 611 Grand Blvd.
gers_id: 166287b4-b149-46b7-bd29-c8b308ed998b
status: held
publishable: false
held_reason: No digitized nomination sources; inferred school massing ships held pending source review.
lon: -122.6379255
lat: 45.6242809
eave_height_m: 8.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008454
quality:
  verdict: HELD
  score: 2.6
  mean: 2.6
  held_reason: No digitized nomination sources; inferred school massing ships held pending source review.
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Text/photos not digitized; Facade/material/roof inferred from footprint+height only
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint_fit: 3.0
    mean: 2.6
  initial_scores:
    massing: 2.5
    openings: 2.5
    features: 2.0
    materials: 2.5
    footprint_fit: 3.0
    mean: 2.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.0, mean 2.60;
    largest fix: entrance steps emphasis added; classroom grid unchanged. Still inferred.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/100008454/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100008454 — Northrop Primary School

611 Grand Blvd., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.60. GERS `166287b4-b149-46b7-bd29-c8b308ed998b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6379255, 45.6242809); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Nomination Text/Photos not digitized; no S7 evidence. Long school footprint 85x18 m fill 0.98, Overture height 8.9 m, medium match. Model is footprint massing + classroom bay rhythm inferred, explicitly labelled.

Photo status: Not digitized; not photo-reviewed.

Footprint: Overture 2026-12-16.0, 85.2 x 18.0 m UV plan, fill 0.98, area 1507 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance steps emphasis added; classroom grid unchanged. Still inferred.

Initial scores (stage 3): massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.0, mean 2.50.

Final scores (stage 5): massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.0, mean 2.60.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: No digitized nomination sources; inferred school massing ships held pending source review.

## Gaps / inferred / unseen

- Text/photos not digitized
- Facade/material/roof inferred from footprint+height only
