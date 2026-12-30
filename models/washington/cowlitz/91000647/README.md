---
nrhp_ref: '91000647'
nrhp_refs_all:
- '91000647'
name: US Post Office--Longview Main
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1603 Larch St.
gers_id: 17f8bda2-2776-4628-937d-46c2e169256e
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.939009
lat: 46.1378886
eave_height_m: 9.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000647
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
  footprint_mismatch: Large footprint includes rear/addition mass; Flat rear roof under front gable
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: colonnade pilasters missing; added bay pilasters, eight-bay grid unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/91000647/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000647 — US Post Office--Longview Main

1603 Larch St., Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `17f8bda2-2776-4628-937d-46c2e169256e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9390090, 46.1378886); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story brick/sandstone post office raised basement, green tile gable roof front/flat rear, symmetrical eight window bays flanked brick corners, sandstone basement/parapet coping, mailing platform, rear paired bays; photo colonnaded front, gable roof, brick wings.

Photo status: Photos p.1 viewed: front/side, columns, tile gable roof, brick facade.

Footprint: Overture 2026-12-16.0, 47.0 x 44.1 m UV plan, fill 0.90, area 1870 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: colonnade pilasters missing; added bay pilasters, eight-bay grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Large footprint includes rear/addition mass
- Flat rear roof under front gable
