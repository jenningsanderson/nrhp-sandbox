---
nrhp_ref: '82004202'
nrhp_refs_all:
- '82004202'
name: Green, Albert and Letha, House and Barn
state: washington
county: Clark
county_slug: clark
city: Battle Ground
address: 25716 NE Lewisville Hwy.
gers_id: 35883f9d-af51-4592-a547-7e73506b5270
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.5479241
lat: 45.8091095
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004202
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
  footprint_mismatch: Third-story pavilion simplified to cupola mass; Barn not modelled (matched house); T-plan
    additions in footprint polygon
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40;
    largest fix: veranda rail missing; added rail, pavilion/window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/82004202/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 82004202 — Green, Albert and Letha, House and Barn

25716 NE Lewisville Hwy., Battle Ground, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `35883f9d-af51-4592-a547-7e73506b5270`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.5479241, 45.8091095); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story woodframe farmhouse T-plan gable roofs, kitchen wing replaced by two-story west addition/screened porch, north upper gabled bay over porch, wide veranda west/south, third-story open pavilion with gable-on-hip roof; barn 60x60 ft separate.

Photo status: Photos p.1 viewed: south elevation, pagoda-like third-story pavilion, veranda, gable wings.

Footprint: Overture 2026-12-16.0, 14.1 x 15.3 m UV plan, fill 0.82, area 177 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda rail missing; added rail, pavilion/window rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Third-story pavilion simplified to cupola mass
- Barn not modelled (matched house)
- T-plan additions in footprint polygon
