---
nrhp_ref: '75001844'
nrhp_refs_all:
- '75001844'
name: Cedar Creek Grist Mill
state: washington
county: Clark
county_slug: clark
city: Woodland
address: 9 mi. E of Woodland on Cedar Creek
gers_id: 490af31d-76c5-41d5-b8c7-691e1b8f4747
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.583247
lat: 45.9384107
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001844.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001844.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001844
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
  footprint_mismatch: Waterwheel/turbine/flume not modelled; Creek slope/stilts simplified to foundation
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30;
    largest fix: mill sign/frieze band missing; added band under eave (lettering not fabricated), square-window
    rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/75001844/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001844 — Cedar Creek Grist Mill

9 mi. E of Woodland on Cedar Creek, Woodland, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `490af31d-76c5-41d5-b8c7-691e1b8f4747`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.5832470, 45.9384107); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Wood grist mill on creek: tall board-sided mill block with gable roof, half-story 14x16 ft addition same material, square window creek side, turbine shaft below main floors; photo shows weathered vertical boards, small square windows, stilted lower level over creek.

Photo status: Photos p.1 viewed: south side, tall wood mill, gable roof, lower turbine level.

Footprint: Overture 2026-12-16.0, 23.2 x 8.9 m UV plan, fill 0.89, area 183 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: mill sign/frieze band missing; added band under eave (lettering not fabricated), square-window rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.0, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Waterwheel/turbine/flume not modelled
- Creek slope/stilts simplified to foundation
