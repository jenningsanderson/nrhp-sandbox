---
nrhp_ref: '79002526'
nrhp_refs_all:
- '79002526'
name: Heisen, Henry, House
state: washington
county: Clark
county_slug: clark
city: Heisson
address: 27904 NE 174th Ave.
gers_id: f3b969a7-f4c9-4bf6-81b6-bd63670da99c
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.49382
lat: 45.8248244
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002526.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002526.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002526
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
  footprint_mismatch: Decorative gable screen simplified to brackets; Porch enclosure simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: porch rail missing; added rail, gable/window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/79002526/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 79002526 — Heisen, Henry, House

27904 NE 174th Ave., Heisson, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `f3b969a7-f4c9-4bf6-81b6-bd63670da99c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4938200, 45.8248244); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story wood-frame house, concrete foundation replacing timber posts, shiplap/cedar siding, west porch partly enclosed, low porch railings, one remaining chimney; photo: narrow front gable with decorative Stick gable screen, paired windows, side porch.

Photo status: Photos p.1 viewed: west elevation, steep gable, decorative gable, porch right.

Footprint: Overture 2026-12-16.0, 19.5 x 12.7 m UV plan, fill 0.78, area 194 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, gable/window rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Decorative gable screen simplified to brackets
- Porch enclosure simplified
