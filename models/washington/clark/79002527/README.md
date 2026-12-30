---
nrhp_ref: '79002527'
nrhp_refs_all:
- '79002527'
name: Arndt Prune Dryer
state: washington
county: Clark
county_slug: clark
city: Ridgefield
address: SE of Ridgefield at 2109 NW 219th St.
gers_id: 6e09eb03-a77f-4218-9a75-7c3de8e389f5
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.6935509
lat: 45.7786374
eave_height_m: 3.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002527
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Drying tunnels/furnace interior not modelled; Slope/lean-to simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40;
    largest fix: roof vent cap detail missing; added finial at cupola, wall rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/79002527/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 79002527 — Arndt Prune Dryer

SE of Ridgefield at 2109 NW 219th St., Ridgefield, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `6e09eb03-a77f-4218-9a75-7c3de8e389f5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6935509, 45.7786374); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Natural-draft prune dryer: simple one-story wood-frame building on slope, narrow north door/stairs to furnace under building, thermometer in tunnel door; photo shows weathered board walls, broad low gable/shed roof planes, small roof vent/cupola, lean-to side.

Photo status: Photos p.1 viewed: south/east elevations, dilapidated wood dryer, vent on ridge.

Footprint: Overture 2026-12-16.0, 16.7 x 8.8 m UV plan, fill 0.94, area 138 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: roof vent cap detail missing; added finial at cupola, wall rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.0, materials 3.5, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Drying tunnels/furnace interior not modelled
- Slope/lean-to simplified
