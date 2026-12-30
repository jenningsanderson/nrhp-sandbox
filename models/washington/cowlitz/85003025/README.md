---
nrhp_ref: '85003025'
nrhp_refs_all:
- '85003025'
name: Washington Gas and Electric Building
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1346 Fourteenth Ave.
gers_id: ee691944-9cb7-4dd0-afa6-17ac167a6ef8
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.9348576
lat: 46.1382993
eave_height_m: 12.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003025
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
  footprint_mismatch: S7 sparse, form photo-led; Match name differs (General Mortgage) medium confidence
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
    largest fix: frame pilasters missing; added bay pilasters, window grid unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003025/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003025 — Washington Gas and Electric Building

1346 Fourteenth Ave., Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `ee691944-9cb7-4dd0-afa6-17ac167a6ef8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9348576, 46.1382993); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Poured concrete frame utility/office building, retail entry southern bay; photo north/west: light concrete 3-story block, vertical window strips/pilasters, ground storefront/entrance awning, flat parapet cornice.

Photo status: Photos p.1 viewed: north/west elevations, concrete frame, window grid.

Footprint: Overture 2026-12-16.0, 37.2 x 15.7 m UV plan, fill 1.00, area 584 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: frame pilasters missing; added bay pilasters, window grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- S7 sparse, form photo-led
- Match name differs (General Mortgage) medium confidence
