---
nrhp_ref: '85003014'
nrhp_refs_all:
- '85003014'
name: Columbia Theater
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1225 Vandercook Way
gers_id: 439ce086-bc52-41c9-b57c-90f083f1febc
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.9324568
lat: 46.1405783
eave_height_m: 14.5
total_height_m: 15.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003014
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Complex fill 0.65, curved corner in footprint polygon; Ticket booth/sign lettering simplified/not
    fabricated; Auditorium volume not separate
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30;
    largest fix: columnar ground pilasters missing; added bay pilasters, upper grid/marquee unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003014/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003014 — Columbia Theater

1225 Vandercook Way, Longview, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `439ce086-bc52-41c9-b57c-90f083f1febc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9324568, 46.1405783); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Theater symmetrical central entry/auditorium axis, columnar ground story supporting planar upper stories, projecting belt course at second sill, 35 ft entry bay semioctagonal ticket booth/doors, stores/apartments wings, accoladed cornice sign, 1940s marquee; photo curved corner block 4 stories storefronts.

Photo status: Photos p.1 viewed: NW/west elevations, curved corner, marquee, upper window grid.

Footprint: Overture 2026-12-16.0, 46.3 x 49.1 m UV plan, fill 0.65, area 1477 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: columnar ground pilasters missing; added bay pilasters, upper grid/marquee unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Complex fill 0.65, curved corner in footprint polygon
- Ticket booth/sign lettering simplified/not fabricated
- Auditorium volume not separate
