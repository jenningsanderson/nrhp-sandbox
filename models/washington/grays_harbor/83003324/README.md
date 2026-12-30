---
nrhp_ref: '83003324'
nrhp_refs_all:
- '83003324'
name: Cooney, Neil, Mansion
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Cosmopolis
address: 802 E. 5th St.
gers_id: d4b0fe5d-b686-4237-a610-402f0b06e5ff
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -123.7697534
lat: 46.9503816
eave_height_m: 9.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003324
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
  footprint_mismatch: Footprint fill 0.73; Shed dormers simplified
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
    largest fix: porte cochere rail missing; added rail, mansion rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/83003324/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 83003324 — Cooney, Neil, Mansion

802 E. 5th St., Cosmopolis, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `d4b0fe5d-b686-4237-a610-402f0b06e5ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.7697534, 46.9503816); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Mansion generally rectangular 55x75 ft full basement cedar clapboards concrete foundation, main gable roof wide shed dormers glazed sash, porte cochere brick piers concrete bases corbelled capitals; photo NW/NE facades large house gable/hip dormers, porte cochere, chimney.

Photo status: Photos p.1 viewed: NW/NE facades SW, mansion, porte cochere.

Footprint: Overture 2026-12-16.0, 24.8 x 18.4 m UV plan, fill 0.73, area 333 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porte cochere rail missing; added rail, mansion rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint fill 0.73
- Shed dormers simplified
