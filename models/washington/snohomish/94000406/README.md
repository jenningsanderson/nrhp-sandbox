---
nrhp_ref: '94000406'
nrhp_refs_all:
- '94000406'
name: North Creek School
state: washington
county: Snohomish
county_slug: snohomish
city: Bothell
address: 22711 31st Ave. SE.
gers_id: 0d991d30-0fae-4c24-83f3-930f2870068f
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.1836671
lat: 47.7917597
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000406
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match (exact address, NRHP point far); Front gable orientation from photo/footprint
    long edge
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
    largest fix: porch rail missing; added rail, symmetry unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/94000406/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 94000406 — North Creek School

22711 31st Ave. SE., Bothell, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `0d991d30-0fae-4c24-83f3-930f2870068f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.1836671, 47.7917597); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-room schoolhouse: front-facing gable, full-width hipped-roof porch, strict symmetry, frame construction, wood walls/asphalt roof, single interior space.

Photo status: Photos p.1 viewed: southern elevation, front gable, porch posts, symmetric windows, trees.

Footprint: Overture 2026-12-16.0, 17.8 x 10.2 m UV plan, fill 1.00, area 182 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, symmetry unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Low-confidence match (exact address, NRHP point far)
- Front gable orientation from photo/footprint long edge
