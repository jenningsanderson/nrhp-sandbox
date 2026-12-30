---
nrhp_ref: '14001245'
nrhp_refs_all:
- '14001245'
name: YMCA Building-Walla Walla
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 28 S. Spokane St.
gers_id: 96a044f2-4b33-432f-8f62-108da05b0eb7
status: finished
publishable: true
held_reason: null
lon: -118.335616
lat: 46.0679764
eave_height_m: 14.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001245
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Photos not digitized; South additions in footprint; Medallions/date plaque not fabricated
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
    largest fix: bay pilasters/quoins emphasis added; Beaux Arts grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/14001245/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 14001245 — YMCA Building-Walla Walla

28 S. Spokane St., Walla Walla, Walla Walla County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `96a044f2-4b33-432f-8f62-108da05b0eb7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3356160, 46.0679764); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Beaux Arts YMCA three stories daylight basement concrete foundation steel/timber, rusticated sandstone base Flemish bond red/dark brick, segmented sandstone lintels belt coursing, wood windows central paired bays, pressed metal cornice removed/stucco entablature medallions quoin caps date plaque, south additions.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 36.9 x 23.1 m UV plan, fill 1.00, area 848 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters/quoins emphasis added; Beaux Arts grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- South additions in footprint
- Medallions/date plaque not fabricated
