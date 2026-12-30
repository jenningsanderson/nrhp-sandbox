---
nrhp_ref: '91000641'
nrhp_refs_all:
- '91000641'
name: US Post Office--Chehalis Main
state: washington
county: Lewis
county_slug: lewis
city: Chehalis
address: 1031 NW. Cascade
gers_id: 4ef26f33-1f43-4bc4-b0b2-bf8c362d65f0
status: finished
publishable: true
held_reason: null
lon: -122.9675796
lat: 46.6629699
eave_height_m: 8.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000641
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Second story dormers simplified; Rear platform simplified canopy
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: bay pilasters missing; added pilasters, symmetrical rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/91000641/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000641 — US Post Office--Chehalis Main

1031 NW. Cascade, Chehalis, Lewis County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `4ef26f33-1f43-4bc4-b0b2-bf8c362d65f0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9675796, 46.6629699); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Georgian Revival two-story red brick post office raised basement, low brick parapet cornice, three triangular pedimented dormers copper hip roof, symmetrical east facade two window bays each side centred entry, terra cotta, rear flat roof marquee platform.

Photo status: Photos p.1 viewed: brick facade arched windows, hip roof, cornice.

Footprint: Overture 2026-12-16.0, 33.7 x 18.0 m UV plan, fill 1.00, area 605 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, symmetrical rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Second story dormers simplified
- Rear platform simplified canopy
