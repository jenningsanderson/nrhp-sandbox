---
nrhp_ref: '72001268'
nrhp_refs_all:
- '72001268'
name: Covington House
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 4208 Main St.
gers_id: b727fffc-f70b-443d-8f91-56f4628cfb31
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -122.6663152
lat: 45.6522899
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001268
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Log coursing approximated; Rear wing in footprint rectangle
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.1
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.0
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.0, features 3.5, materials 3.0, footprint fit 2.5, mean 3.10;
    largest fix: chimney cap missing; added cap, log rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/72001268/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 72001268 — Covington House

4208 Main St., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `b727fffc-f70b-443d-8f91-56f4628cfb31`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6663152, 45.6522899); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Log house rectangle with rear wing, simple gable cedar-shake roof, clapboard gable ends, large chimney at one end; photo: horizontal logs, small porch/awning, stone chimney left, few windows.

Photo status: Photos p.1 viewed: looking east, log walls, gable roof, chimney.

Footprint: Overture 2026-12-16.0, 20.6 x 10.8 m UV plan, fill 1.00, area 223 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: chimney cap missing; added cap, log rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.0, materials 3.0, footprint fit 2.5, mean 3.00.

Final scores (stage 5): massing 3.5, openings 3.0, features 3.5, materials 3.0, footprint fit 2.5, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Log coursing approximated
- Rear wing in footprint rectangle
