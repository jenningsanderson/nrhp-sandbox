---
nrhp_ref: '91000189'
nrhp_refs_all:
- '91000189'
name: Three Lakes Patrol Cabin
state: washington
county: Lewis
county_slug: lewis
city: Ohanapecosh
address: Mt. Rainier National Park
gers_id: 5ac97082-596a-461c-807d-a02911ec802a
status: held
publishable: false
held_reason: Sparse sources + low-confidence match; inferred cabin ships held.
lon: -121.473495
lat: 46.7632042
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000189.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000189.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000189
quality:
  verdict: HELD
  score: 2.8
  mean: 2.8
  held_reason: Sparse sources + low-confidence match; inferred cabin ships held.
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Text sparse/photos not digitized; Low-confidence match; Facade/material inferred
  gaps_count: 3
  judge_scores:
    massing: 2.5
    openings: 3.0
    features: 3.0
    materials: 3.0
    footprint_fit: 2.5
    mean: 2.8
  initial_scores:
    massing: 2.5
    openings: 3.0
    features: 2.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 2.7
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.0, features 3.0, materials 3.0, footprint fit 2.5, mean 2.80;
    largest fix: porch rail missing; added rail, cabin rhythm unchanged. Still inferred.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/91000189/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000189 — Three Lakes Patrol Cabin

Mt. Rainier National Park, Ohanapecosh, Lewis County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.80. GERS `5ac97082-596a-461c-807d-a02911ec802a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.4734950, 46.7632042); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Patrol cabin; Text extract almost empty, Photos not digitized. Low-confidence named match footprint 63 m2. Rustic cabin massing inferred from name/footprint only, explicitly labelled.

Photo status: Photos PDF not digitized placeholder; not photo-reviewed.

Footprint: Overture 2026-12-16.0, 8.7 x 7.2 m UV plan, fill 1.00, area 63 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, cabin rhythm unchanged. Still inferred.

Initial scores (stage 3): massing 2.5, openings 3.0, features 2.5, materials 3.0, footprint fit 2.5, mean 2.70.

Final scores (stage 5): massing 2.5, openings 3.0, features 3.0, materials 3.0, footprint fit 2.5, mean 2.80.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Sparse sources + low-confidence match; inferred cabin ships held.

## Gaps / inferred / unseen

- Text sparse/photos not digitized
- Low-confidence match
- Facade/material inferred
