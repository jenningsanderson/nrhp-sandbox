---
nrhp_ref: '100009679'
nrhp_refs_all:
- '100009679'
name: Weyerhaeuser Timber Company Office Building
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 615 Millwright Loop N
gers_id: ec87aacd-2b4e-4b49-943f-67058c0d69e4
status: held
publishable: false
held_reason: No digitized nomination sources; inferred massing ships held pending source review.
lon: -122.2218917
lat: 48.0013684
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009679
quality:
  verdict: HELD
  score: 2.7
  mean: 2.7
  held_reason: No digitized nomination sources; inferred massing ships held pending source review.
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Text/photos not digitized; Facade/material/roof inferred from footprint+height only
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint_fit: 3.5
    mean: 2.7
  initial_scores:
    massing: 2.5
    openings: 2.5
    features: 2.0
    materials: 2.5
    footprint_fit: 3.5
    mean: 2.6
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.5, mean 2.70;
    largest fix: entrance steps emphasis added; bay rhythm unchanged. Still inferred.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/100009679/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100009679 — Weyerhaeuser Timber Company Office Building

615 Millwright Loop N, Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.70. GERS `ec87aacd-2b4e-4b49-943f-67058c0d69e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2218917, 48.0013684); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Nomination Text/Photos not digitized; no S7 evidence. High-confidence named match Weyerhaeuser Office Building, footprint 416 m2 fill 0.79, Overture height 9.1 m. Model is footprint massing + office bay rhythm inferred, explicitly labelled.

Photo status: Not digitized; not photo-reviewed.

Footprint: Overture 2026-12-16.0, 20.9 x 25.3 m UV plan, fill 0.79, area 416 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance steps emphasis added; bay rhythm unchanged. Still inferred.

Initial scores (stage 3): massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.5, mean 2.60.

Final scores (stage 5): massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.5, mean 2.70.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: No digitized nomination sources; inferred massing ships held pending source review.

## Gaps / inferred / unseen

- Text/photos not digitized
- Facade/material/roof inferred from footprint+height only
