---
nrhp_ref: '91000640'
nrhp_refs_all:
- '91000640'
name: US Post Office--Centralia Main
state: washington
county: Lewis
county_slug: lewis
city: Centralia
address: 214 W. Locust
gers_id: de4f58eb-0caa-491b-891a-2890ab64c3d4
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -122.9569387
lat: 46.7154379
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000640.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000640.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000640
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Mailing platform simplified; Mural interior not modelled
  gaps_count: 3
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
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: bay pilasters missing; added pilasters, five-bay rhythm redistributed unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/91000640/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000640 — US Post Office--Centralia Main

214 W. Locust, Centralia, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `de4f58eb-0caa-491b-891a-2890ab64c3d4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9569387, 46.7154379); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Single-story red brick post office raised basement, sandstone surrounds/panels/lintels/belt courses, plain brick parapet sandstone coping flat tar roof, five-bay south facade centred entry, Tenino sandstone basement, side/rear bays mailing platform.

Photo status: Photos p.1 viewed: brick block, tall windows, parapet, entry.

Footprint: Overture 2026-12-16.0, 29.2 x 27.7 m UV plan, fill 0.78, area 631 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, five-bay rhythm redistributed unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Mailing platform simplified
- Mural interior not modelled
