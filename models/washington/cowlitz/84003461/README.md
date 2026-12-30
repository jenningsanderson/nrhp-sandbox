---
nrhp_ref: '84003461'
nrhp_refs_all:
- '84003461'
name: Tennant, J. D., House
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 420 Rutherglen Rd.
gers_id: 9a33474b-2469-4815-8661-f6c179427666
status: finished
publishable: true
held_reason: null
lon: -122.99282
lat: 46.1515373
eave_height_m: 9.8
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003461
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Porte cochere/solarium in footprint rectangle; Palladian windows simplified arch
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
    largest fix: veranda rail missing; added rail, Palladian/dormer rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/84003461/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 84003461 — Tennant, J. D., House

420 Rutherglen Rd., Longview, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `9a33474b-2469-4815-8661-f6c179427666`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9928200, 46.1515373); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Three-story mansion ~115x45 ft rectangular, rough-cut stone foundation/basement, porte cochere north, one-story solarium west, broad south veranda, Palladian windows in four third-story gable ends, three hip dormers south slope, lapped cedar siding, stone chimney, classical details.

Photo status: Photos p.1 viewed: southeast facade, white mansion, veranda columns, dormers/gables.

Footprint: Overture 2026-12-16.0, 29.8 x 13.5 m UV plan, fill 1.00, area 400 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda rail missing; added rail, Palladian/dormer rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Porte cochere/solarium in footprint rectangle
- Palladian windows simplified arch
