---
nrhp_ref: '94000801'
nrhp_refs_all:
- '94000801'
name: Swain, William, House
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: W. 315 Main St.
gers_id: b7146776-2d84-48dc-a5ba-dc8b1d6a3ffd
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -117.1846493
lat: 46.730549
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000801
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Hillside basement/garage simplified foundation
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
    largest fix: porch rail missing; added rail, hillside rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/94000801/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 94000801 — Swain, William, House

W. 315 Main St., Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `b7146776-2d84-48dc-a5ba-dc8b1d6a3ffd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1846493, 46.7305490); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story wood balloon frame house hillside exposing three-story basement elevation, brick foundation, modified square plan, front porch pillars/steps, second dormer double window, green shingle siding second story, multi-level roof, basement garage/coal door east.

Photo status: Photos p.1 viewed: house behind fence/trees, gable roof, dormer, porch.

Footprint: Overture 2026-12-16.0, 15.2 x 12.3 m UV plan, fill 0.81, area 152 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, hillside rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Hillside basement/garage simplified foundation
