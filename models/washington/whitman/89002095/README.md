---
nrhp_ref: '89002095'
nrhp_refs_all:
- '89002095'
name: United Presbyterian Church
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: 430 Maple St.
gers_id: d66788be-e31b-4fc3-826b-a4169c7003d1
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -117.176419
lat: 46.7317221
eave_height_m: 11.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002095
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Second tower/rose window simplified; Older frame church rear in footprint
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: tower windows missing; added tower windows, twin-tower facade simplified one modelled tower + false
    front, rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/89002095/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 89002095 — United Presbyterian Church

430 Maple St., Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `d66788be-e31b-4fc3-826b-a4169c7003d1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1764190, 46.7317221); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Romanesque Revival sandstone church basalt foundation, principal gable facade flanked pair crenelated towers 16 ft square 62 ft high, rose/stained glass large arched window centre, flat arch windows below, entrance west tower steps, older frame church rear/octagonal wing.

Photo status: Photos p.1 viewed: facade looking east, twin crenelated towers, rose window, stone walls.

Footprint: Overture 2026-12-16.0, 31.0 x 17.4 m UV plan, fill 1.00, area 539 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: tower windows missing; added tower windows, twin-tower facade simplified one modelled tower + false front, rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Second tower/rose window simplified
- Older frame church rear in footprint
