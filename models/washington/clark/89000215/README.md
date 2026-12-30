---
nrhp_ref: '89000215'
nrhp_refs_all:
- '89000215'
name: Venersborg School
state: washington
county: Clark
county_slug: clark
city: Battle Ground
address: NE 209th St at NE 242nd Ave.
gers_id: d8945f32-7f94-4945-98ce-cc13503691dc
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.4235721
lat: 45.773196
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000215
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
  footprint_mismatch: Shed addition/privies simplified or separate; Open belfry simplified solid cupola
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: belfry finial missing; added finial, school rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/89000215/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 89000215 — Venersborg School

NE 209th St at NE 242nd Ave., Battle Ground, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `d8945f32-7f94-4945-98ce-cc13503691dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4235721, 45.7731960); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-room 1.5-story wood frame gabled schoolhouse rectangular, weatherboard/shingle, asphalt roof, shed addition along gable, square hip-roof open belfry straddling ridge north, brick chimney east slope, enclosed porch double doors north, irregular fenestration, privies separate.

Photo status: Photos p.1 viewed: north elevation, dark weatherboard, gable, double doors, paired windows.

Footprint: Overture 2026-12-16.0, 10.8 x 10.8 m UV plan, fill 1.00, area 116 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: belfry finial missing; added finial, school rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Shed addition/privies simplified or separate
- Open belfry simplified solid cupola
