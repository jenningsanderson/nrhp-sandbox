---
nrhp_ref: '01000431'
nrhp_refs_all:
- '01000431'
name: Waitsburg High School
state: washington
county: Walla Walla
county_slug: walla_walla
city: Waitsburg
address: 421 Coopei St.
gers_id: b7dd69fb-3b4a-459f-ac3f-6f345bbca1a0
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence complex school match; ships held, quality noted.'
lon: -118.152755
lat: 46.2672528
eave_height_m: 12.5
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000431.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000431.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000431
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence complex school match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Auditorium/addition complex footprint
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
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: bay pilasters missing; added pilasters, school grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/01000431/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 01000431 — Waitsburg High School

421 Coopei St., Waitsburg, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `b7dd69fb-3b4a-459f-ac3f-6f345bbca1a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.1527550, 46.2672528); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Renaissance Revival brick high school white terra cotta door/window/cornice Beaux-Arts trim, white concrete foundation basement windows, frieze/projecting cornice door crown, terra cotta belt course/parapet coping, wings/auditorium/1964 addition; photo long brick school arched windows, parapet, entries.

Photo status: Photos p.1 viewed: school facade, arched grid, parapet.

Footprint: Overture 2026-12-16.0, 44.5 x 39.9 m UV plan, fill 0.81, area 1436 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, school grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence complex school match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Auditorium/addition complex footprint
