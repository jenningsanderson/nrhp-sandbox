---
nrhp_ref: 05000922
nrhp_refs_all:
- 05000922
name: Hubbard Bungalow
state: washington
county: Lewis
county_slug: lewis
city: Centralia
address: 717 N. Washington Ave.
gers_id: cff7cc8d-940f-4308-bd1b-bf484f78019d
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence complex footprint; ships held, quality noted.'
lon: -122.9621566
lat: 46.7247336
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000922
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence complex footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence complex footprint fill 0.57; Octagonal bay simplified tower
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: porch rail missing; added rail, dormer/bay rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/05000922/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 05000922 — Hubbard Bungalow

717 N. Washington Ave., Centralia, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `cff7cc8d-940f-4308-bd1b-bf484f78019d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9621566, 46.7247336); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Craftsman bungalow side gable roof three gable dormers main, shed dormer rear, second octagonal bay conical roof, wood frame concrete foundation sandstone trim, rusticated stone/brick chimneys, broad eaves braces exposed rafter tails, weatherboard/shingle.

Photo status: Photos p.1 viewed: street facade through trees, bungalow dormers/porch.

Footprint: Overture 2026-12-16.0, 16.8 x 28.6 m UV plan, fill 0.57, area 274 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, dormer/bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence complex footprint; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence complex footprint fill 0.57
- Octagonal bay simplified tower
