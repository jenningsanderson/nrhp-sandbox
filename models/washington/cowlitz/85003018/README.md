---
nrhp_ref: '85003018'
nrhp_refs_all:
- '85003018'
name: Longview Women's Clubhouse
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 835 Twenty-first Ave.
gers_id: 7d527cef-12e4-43f6-beea-6cd65a13fd90
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.9477225
lat: 46.131942
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003018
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
  footprint_mismatch: Projecting fireside wing in footprint polygon fill 0.75; Stone chimney approximated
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
    largest fix: porch rail missing; added rail, cottage rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003018/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003018 — Longview Women's Clubhouse

835 Twenty-first Ave., Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `7d527cef-12e4-43f6-beea-6cd65a13fd90`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9477225, 46.1319420); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story wood frame clubhouse, concrete foundation partial basement, larger wing + projecting fireside room, stone chimney breaks ridge at collar-truss room end; photo east/north: low gabled wings, shingle/wood walls, stone chimney, cottage windows.

Photo status: Photos p.1 viewed: east/north elevations, gabled clubhouse, chimney.

Footprint: Overture 2026-12-16.0, 27.9 x 17.3 m UV plan, fill 0.75, area 364 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, cottage rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Projecting fireside wing in footprint polygon fill 0.75
- Stone chimney approximated
