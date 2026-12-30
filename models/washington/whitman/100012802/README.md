---
nrhp_ref: '100012802'
nrhp_refs_all:
- '100012802'
name: Interstate Telephone Co. - Pullman
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: 125 NW Olsen Street
gers_id: 68d5a1d4-84b2-4066-83c7-e737251ffef8
status: held
publishable: false
held_reason: No digitized nomination sources; inferred massing ships held pending source review.
lon: -117.1827056
lat: 46.7312177
eave_height_m: 10.5
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012802
quality:
  verdict: HELD
  score: 2.6
  mean: 2.6
  held_reason: No digitized nomination sources; inferred massing ships held pending source review.
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Text/photos not digitized; Facade/material/roof inferred from footprint only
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
    largest fix: entrance steps emphasis added; bay grid unchanged. Still inferred.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/100012802/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100012802 — Interstate Telephone Co. - Pullman

125 NW Olsen Street, Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.60. GERS `68d5a1d4-84b2-4066-83c7-e737251ffef8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1827056, 46.7312177); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Nomination Text/Photos not digitized; no S7 evidence. Telephone company building footprint 1057 m2 fill 0.96, medium match name Learning Center. Model footprint massing + office bay rhythm inferred, explicitly labelled.

Photo status: Not digitized; not photo-reviewed.

Footprint: Overture 2026-12-16.0, 52.9 x 20.9 m UV plan, fill 0.96, area 1057 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance steps emphasis added; bay grid unchanged. Still inferred.

Initial scores (stage 3): massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.0, mean 2.50.

Final scores (stage 5): massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.0, mean 2.60.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: No digitized nomination sources; inferred massing ships held pending source review.

## Gaps / inferred / unseen

- Text/photos not digitized
- Facade/material/roof inferred from footprint only
