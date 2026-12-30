---
nrhp_ref: '79002533'
nrhp_refs_all:
- '79002533'
name: Polson, F. Arnold, House and Polson, Alex, Grounds
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 1611 Riverside Ave.
gers_id: 77e155df-bdb5-4d6f-935a-dec209504b02
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -123.8806213
lat: 46.9787961
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002533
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
  footprint_mismatch: Garage wing/grounds in footprint; Piling foundation simplified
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
    largest fix: portico rail missing; added rail, Colonial rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/79002533/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 79002533 — Polson, F. Arnold, House and Polson, Alex, Grounds

1611 Riverside Ave., Hoquiam, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `77e155df-bdb5-4d6f-935a-dec209504b02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8806213, 46.9787961); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Colonial house cedar shingle siding/roofing, garage wing 1.5-story northeast, timber/double piling foundation, grounds; photo south main facade long dark shingle house, white windows, central portico/entry, dormers, wings.

Photo status: Photos p.1 viewed: south main facade, long Colonial house, portico.

Footprint: Overture 2026-12-16.0, 36.0 x 11.9 m UV plan, fill 0.78, area 335 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: portico rail missing; added rail, Colonial rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Garage wing/grounds in footprint
- Piling foundation simplified
