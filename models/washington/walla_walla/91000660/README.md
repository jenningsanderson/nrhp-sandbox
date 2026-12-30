---
nrhp_ref: '91000660'
nrhp_refs_all:
- '91000660'
name: US Post Office--Walla Walla Main
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 128 N. Second St.
gers_id: 21421a25-acfb-46b0-88a2-1a2bba53c8d4
status: finished
publishable: true
held_reason: null
lon: -118.3400377
lat: 46.0682601
eave_height_m: 10.5
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000660
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Rear addition in footprint; Balconets/marble simplified
  gaps_count: 2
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
    largest fix: bay pilasters missing; added pilasters, seven-bay rhythm redistributed unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/91000660/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000660 — US Post Office--Walla Walla Main

128 N. Second St., Walla Walla, Walla Walla County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `21421a25-acfb-46b0-88a2-1a2bba53c8d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3400377, 46.0682601); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story brick post office raised basement sandstone basement gray brick upper, symmetrical seven bays semicircular first/flat arch second, ribbed low hip roof, marble circles/brick stretchers soldier course, cast concrete cornice, rear five-bay addition/loading platform marquee, balconets/corbel table/brackets eaves.

Photo status: Photos p.1 viewed: facade, arched bays, hip roof, cornice.

Footprint: Overture 2026-12-16.0, 38.0 x 30.7 m UV plan, fill 0.99, area 1160 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, seven-bay rhythm redistributed unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Rear addition in footprint
- Balconets/marble simplified
