---
nrhp_ref: '78002745'
nrhp_refs_all:
- '78002745'
name: SIERRA (motor ship)
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Aberdeen
address: 1401 Sargent Blvd.
gers_id: 4ab2db27-d2d2-417f-ba88-b875714f9680
status: held
publishable: false
held_reason: 'Footprint fit 1.5: ship matched to pavilion footprint; ships held as non-building pending rematch/removal.'
lon: -123.800021
lat: 46.9770765
eave_height_m: 5.5
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002745
quality:
  verdict: HELD
  score: 2.5
  mean: 2.5
  held_reason: 'Footprint fit 1.5: ship matched to pavilion footprint; ships held as non-building pending rematch/removal.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Ship not building; footprint is Rotary Log Pavilion likely wrong; Hull/hatches/mast simplified
    massing
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 2.5
    features: 3.0
    materials: 3.0
    footprint_fit: 1.5
    mean: 2.5
  initial_scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 3.0
    footprint_fit: 1.5
    mean: 2.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 2.5, features 3.0, materials 3.0, footprint fit 1.5, mean 2.50;
    largest fix: hull band/sign emphasis added; ship remains held non-building, lettering not fabricated.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/78002745/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 78002745 — SIERRA (motor ship)

1401 Sargent Blvd., Aberdeen, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.50. GERS `4ab2db27-d2d2-417f-ba88-b875714f9680`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8000210, 46.9770765); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: SIERRA motor ship, not a building: 210.6 ft long 42.5 ft beam, cargo holds/hatches forward/aft engine room, listed/damaged towed port. Matched footprint named Rotary Log Pavilion, low-confidence wrong identity. Model is held ship-hull massing on footprint, explicitly non-building/wrong footprint.

Photo status: Photos p.1 viewed: ship afloat Chahalis River, hull/superstructure/mast.

Footprint: Overture 2026-12-16.0, 27.7 x 29.2 m UV plan, fill 0.87, area 704 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: hull band/sign emphasis added; ship remains held non-building, lettering not fabricated.

Initial scores (stage 3): massing 2.5, openings 2.5, features 2.5, materials 3.0, footprint fit 1.5, mean 2.40.

Final scores (stage 5): massing 2.5, openings 2.5, features 3.0, materials 3.0, footprint fit 1.5, mean 2.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 1.5: ship matched to pavilion footprint; ships held as non-building pending rematch/removal.

## Gaps / inferred / unseen

- Ship not building; footprint is Rotary Log Pavilion likely wrong
- Hull/hatches/mast simplified massing
