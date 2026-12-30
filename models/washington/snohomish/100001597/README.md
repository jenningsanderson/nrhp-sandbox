---
nrhp_ref: '100001597'
nrhp_refs_all:
- '100001597'
name: Bush House
state: washington
county: Snohomish
county_slug: snohomish
city: Index
address: 308 5th St.
gers_id: e0ba0497-faf1-4d2a-a603-ff7ac6be406f
status: held
publishable: false
held_reason: 'Below pass bar: footprint fill 0.69 / two-phase L-plan and no digitized photos; model ships with quality
  noted, independent re-review queued.'
lon: -121.5555839
lat: 47.8210653
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001597
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Below pass bar: footprint fill 0.69 / two-phase L-plan and no digitized photos; model ships with
    quality noted, independent re-review queued.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; orientation/front edge inferred from footprint + Index Ave description;
    Two-phase/rear addition massing simplified to footprint polygon; Porch wrap simplified to front porch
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
    largest fix: false-front read as plain parapet; added sign/frieze band below parapet and kept symmetric bays
    (no lettering fabricated).'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/100001597/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100001597 — Bush House

308 5th St., Index, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `e0ba0497-faf1-4d2a-a603-ff7ac6be406f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.5555839, 47.8210653); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: 2.5-story rectangular hotel in two phases: western false-front parapet hiding gable, side-gable addition with three gable dormers, cedar shake roof, three brick chimneys, flat porch wrapping facades on rectangular posts, white shiplap, dark-green trim, symmetric 2/2 windows, three half-light doors with transoms.

Photo status: Photos PDF not digitized (small placeholder response in cache fetch); text-only/substitute label, S7 description used, not photo-reviewed.

Footprint: Overture 2026-12-16.0, 25.9 x 24.7 m UV plan, fill 0.69, area 442 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: false-front read as plain parapet; added sign/frieze band below parapet and kept symmetric bays (no lettering fabricated).

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below pass bar: footprint fill 0.69 / two-phase L-plan and no digitized photos; model ships with quality noted, independent re-review queued.

## Gaps / inferred / unseen

- Photos not digitized; orientation/front edge inferred from footprint + Index Ave description
- Two-phase/rear addition massing simplified to footprint polygon
- Porch wrap simplified to front porch
