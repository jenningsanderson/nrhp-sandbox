---
nrhp_ref: '78002738'
nrhp_refs_all:
- '78002738'
name: House of Providence
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 400 E. Evergreen Blvd.
gers_id: 0a065856-18c6-4076-98d5-f533c71ca518
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex academy footprint with additions; ships held, quality noted.'
lon: -122.6683351
lat: 45.629383
eave_height_m: 12.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002738
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex academy footprint with additions; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Complex footprint fill 0.57, wings roofed as one hip; Pediment/hood mould ornament simplified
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
    largest fix: cupola/belfry openings missing; added tower windows, facade grid unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/78002738/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 78002738 — House of Providence

400 E. Evergreen Blvd., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `0a065856-18c6-4076-98d5-f533c71ca518`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6683351, 45.6293830); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Three-story brick academy + full basement, west wing/kitchen/service additions, central pedimented south entrance bay with corbelled hood moulds/keystones, regular windows, hip roof and central cupola/belfry in photo, symmetrical wings.

Photo status: Photos p.1 viewed: south elevation Evergreen Blvd, central tower/cupola, brick wings, hip roof.

Footprint: Overture 2026-12-16.0, 50.1 x 74.2 m UV plan, fill 0.57, area 2122 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: cupola/belfry openings missing; added tower windows, facade grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex academy footprint with additions; ships held, quality noted.

## Gaps / inferred / unseen

- Complex footprint fill 0.57, wings roofed as one hip
- Pediment/hood mould ornament simplified
