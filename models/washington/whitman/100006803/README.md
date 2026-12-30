---
nrhp_ref: '100006803'
nrhp_refs_all:
- '100006803'
name: Whitman County Library
state: washington
county: Whitman
county_slug: whitman
city: Colfax
address: 102 South Main St.
gers_id: 93a908c4-0d63-428c-9997-3296f50a538f
status: held
publishable: false
held_reason: No digitized nomination sources; inferred library massing ships held pending source review.
lon: -117.3650917
lat: 46.8806817
eave_height_m: 8.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006803
quality:
  verdict: HELD
  score: 2.7
  mean: 2.7
  held_reason: No digitized nomination sources; inferred library massing ships held pending source review.
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Text/photos not digitized; Facade/material/roof inferred from footprint only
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
    largest fix: entrance steps emphasis added; bay grid unchanged. Still inferred.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/100006803/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100006803 — Whitman County Library

102 South Main St., Colfax, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.70. GERS `93a908c4-0d63-428c-9997-3296f50a538f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.3650917, 46.8806817); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Nomination Text/Photos not digitized; no S7 evidence. High-confidence named library match, footprint 714 m2 fill 0.87. Model footprint massing + library bay rhythm inferred, explicitly labelled.

Photo status: Not digitized; not photo-reviewed.

Footprint: Overture 2026-12-16.0, 27.9 x 29.4 m UV plan, fill 0.87, area 714 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance steps emphasis added; bay grid unchanged. Still inferred.

Initial scores (stage 3): massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 3.5, mean 2.60.

Final scores (stage 5): massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 3.5, mean 2.70.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: No digitized nomination sources; inferred library massing ships held pending source review.

## Gaps / inferred / unseen

- Text/photos not digitized
- Facade/material/roof inferred from footprint only
