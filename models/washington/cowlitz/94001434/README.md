---
nrhp_ref: '94001434'
nrhp_refs_all:
- '94001434'
name: Catlin, Adam, House
state: washington
county: Cowlitz
county_slug: cowlitz
city: Kelso
address: 202 NW. Second Ave.
gers_id: a8f4d9ca-1e4c-4e25-92cb-05a26d06e465
status: finished
publishable: true
held_reason: null
lon: -122.916536
lat: 46.146769
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001434
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Skylight not modelled; Rear elongation in footprint rectangle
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
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: porch rail missing; added rail, Classic Box rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/94001434/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 94001434 — Catlin, Adam, House

202 NW. Second Ave., Kelso, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `a8f4d9ca-1e4c-4e25-92cb-05a26d06e465`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9165360, 46.1467690); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Classic Box full two-story wood house, elongated hip roof to rear, concrete/brick foundation/basement, plain corner trim/window casings, hip-roof porch, skylight deck roof 1993; photo east view: hip roof/dormer, full porch columns, symmetric windows, steps.

Photo status: Photos p.1 viewed: east view, hip roof, porch, dormer.

Footprint: Overture 2026-12-16.0, 18.5 x 9.5 m UV plan, fill 1.00, area 176 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, Classic Box rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Skylight not modelled
- Rear elongation in footprint rectangle
