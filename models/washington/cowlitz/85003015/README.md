---
nrhp_ref: '85003015'
nrhp_refs_all:
- '85003015'
name: First Christian Church
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 2000 E. Kessler Blvd.
gers_id: 4f7d38d1-bf81-4cc7-a7b6-0ce7cb91432b
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex T-plan church/hall footprint fill 0.60; ships held, quality noted.'
lon: -122.9468959
lat: 46.1311806
eave_height_m: 8.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003015
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex T-plan church/hall footprint fill 0.60; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Complex fill 0.60 T-plan/hall as one gable mass; Half-timber wing simplified brick; Photo
    distant
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: parapet sign/cross band emphasis added as band (cross not fabricated as statue), Gothic rhythm
    unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003015/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003015 — First Christian Church

2000 E. Kessler Blvd., Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `4f7d38d1-bf81-4cc7-a7b6-0ce7cb91432b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9468959, 46.1311806); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Brick church concrete foundation, parapeted gables stone trim/crosses apex, T plan nave + two-story clerical wing half-timbered brick infill hipped end, recreational hall 1945, square chimney decorative brick corbeled pot, entrance vestibule double door strap hinges.

Photo status: Photos p.1 viewed: west elevation across lake, distant gabled church/annex among trees; detail S7-led.

Footprint: Overture 2026-12-16.0, 55.6 x 28.9 m UV plan, fill 0.60, area 971 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: parapet sign/cross band emphasis added as band (cross not fabricated as statue), Gothic rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex T-plan church/hall footprint fill 0.60; ships held, quality noted.

## Gaps / inferred / unseen

- Complex fill 0.60 T-plan/hall as one gable mass
- Half-timber wing simplified brick
- Photo distant
