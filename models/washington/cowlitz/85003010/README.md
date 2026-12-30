---
nrhp_ref: '85003010'
nrhp_refs_all:
- '85003010'
name: Long, Robert Alexander, High School
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 2903 Nichols Blvd.
gers_id: ceab024b-7efa-4568-8c78-fd29173e5b77
status: held
publishable: false
held_reason: 'Footprint fit 2.5: campus-scale complex footprint; ships held, quality noted.'
lon: -122.9558909
lat: 46.1405758
eave_height_m: 11.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003010
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: campus-scale complex footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Huge complex footprint 5977 m2 fill 0.63, additions as one mass; Octagonal pavilion simplified
    cone tower
  gaps_count: 2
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
    largest fix: bell tower openings missing; added tower windows, school grid unchanged. Clock face not fabricated
    in detail.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003010/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003010 — Long, Robert Alexander, High School

2903 Nichols Blvd., Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `ceab024b-7efa-4568-8c78-fd29173e5b77`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9558909, 46.1405758); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Masonry high school steel/concrete basement, frontal/library wing taller second openings stone keys, central bell tower inset at portico gable: brick base, receding stone pedestal/lighted pavilion, octagonal pavilion/cupola, brick quoining, boxed eaves pilaster returns, slate roof, gym/science/vocational additions.

Photo status: Photos p.1 viewed: south/east elevations, central clock/bell tower, portico columns, brick wings slate hip roofs.

Footprint: Overture 2026-12-16.0, 99.7 x 95.1 m UV plan, fill 0.63, area 5977 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bell tower openings missing; added tower windows, school grid unchanged. Clock face not fabricated in detail.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: campus-scale complex footprint; ships held, quality noted.

## Gaps / inferred / unseen

- Huge complex footprint 5977 m2 fill 0.63, additions as one mass
- Octagonal pavilion simplified cone tower
