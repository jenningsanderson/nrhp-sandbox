---
nrhp_ref: '85003021'
nrhp_refs_all:
- '85003021'
name: Pounder Building
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1208 Commerce Ave.
gers_id: aeb5102b-c169-48fa-9431-7f1a061c47fc
status: finished
publishable: true
held_reason: null
lon: -122.9346338
lat: 46.135682
eave_height_m: 9.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003021
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: S7 sparse, form photo-led; Ornate stucco simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: storefront transom arches missing; added transom row, upper arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003021/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003021 — Pounder Building

1208 Commerce Ave., Longview, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `aeb5102b-c169-48fa-9431-7f1a061c47fc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9346338, 46.1356820); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Rectangular two-story commercial 50x80 ft; photo west elevation: ornate stucco facade, central parapet gable, three arched upper windows, Gothic-arched storefront transoms/awnings, pilasters, sign band.

Photo status: Photos p.1 viewed: west elevation, arched windows/storefronts, parapet gable.

Footprint: Overture 2026-12-16.0, 25.5 x 15.5 m UV plan, fill 0.96, area 381 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: storefront transom arches missing; added transom row, upper arch rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- S7 sparse, form photo-led
- Ornate stucco simplified
