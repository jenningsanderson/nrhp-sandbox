---
nrhp_ref: '14001142'
nrhp_refs_all:
- '14001142'
name: Meyer, Heye H. and Eva, Farmstead
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 13705 NE. 50th Ave.
gers_id: d923625d-e367-4a97-8fc3-1148132d8ca8
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence farmstead house match; ships held, quality noted.'
lon: -122.6197519
lat: 45.7211571
eave_height_m: 4.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001142
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence farmstead house match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Photos not digitized; Low-confidence match, farm buildings separate; Enclosed porch simplified
    open
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: porch brackets emphasis added; Craftsman rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/14001142/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 14001142 — Meyer, Heye H. and Eva, Farmstead

13705 NE. 50th Ave., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `d923625d-e367-4a97-8fc3-1148132d8ca8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6197519, 45.7211571); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Craftsman farmstead: 1.5-story rectangular weatherboard/shingle house, brick chimney, enclosed full-width porch low gable roof brackets, shed dormer west slope, rear/side additions; gambrel barn, garage, pump house separate. Matched footprint 90 m2 likely house only, low-confidence.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 10.4 x 8.7 m UV plan, fill 1.00, area 90 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch brackets emphasis added; Craftsman rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence farmstead house match; ships held, quality noted.

## Gaps / inferred / unseen

- Photos not digitized
- Low-confidence match, farm buildings separate
- Enclosed porch simplified open
