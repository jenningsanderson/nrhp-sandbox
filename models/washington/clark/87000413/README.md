---
nrhp_ref: '87000413'
nrhp_refs_all:
- '87000413'
name: Pomeroy Farm
state: washington
county: Clark
county_slug: clark
city: Yacolt
address: 20902 N.E. Lucia Falls Rd.
gers_id: 36b485a1-723c-4d43-b9dc-d9b5d346ec25
status: held
publishable: false
held_reason: 'Footprint fit 2.5: oversize/long farm footprint vs log house; ships held, quality noted.'
lon: -122.4595664
lat: 45.8408642
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000413
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: oversize/long farm footprint vs log house; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint long rectangle may merge farm structures; Log first story approximated; Barn/other
    buildings not modelled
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
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: porch rail missing; added rail, log/frame rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/87000413/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 87000413 — Pomeroy Farm

20902 N.E. Lucia Falls Rd., Yacolt, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `36b485a1-723c-4d43-b9dc-d9b5d346ec25`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4595664, 45.8408642); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Farm log house: two-story side-gable rectangle, first story logs, frame second story drop siding, shed porch across facade interrupted by central gable, shed wall dormer, regular double-hung/casement fenestration; barn and other farm buildings separate. Matched footprint 403 m2 long rectangle may include more than house.

Photo status: Photos p.1 viewed: southern facade log house, broad gable roof, porch/central gable, dormer.

Footprint: Overture 2026-12-16.0, 31.3 x 12.9 m UV plan, fill 1.00, area 403 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, log/frame rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: oversize/long farm footprint vs log house; ships held, quality noted.

## Gaps / inferred / unseen

- Footprint long rectangle may merge farm structures
- Log first story approximated
- Barn/other buildings not modelled
