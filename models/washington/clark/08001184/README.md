---
nrhp_ref: 08001184
nrhp_refs_all:
- 08001184
name: Amboy United Brethren Church
state: washington
county: Clark
county_slug: clark
city: Amboy
address: 21416 NE 399th St.
gers_id: 0d7cbe6b-15e2-4784-a577-cd63e27a36c9
status: finished
publishable: true
held_reason: null
lon: -122.4532968
lat: 45.9103662
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001184
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: Photos not digitized; Bellcast steeple cap simplified to hip; Basement shown as foundation
  gaps_count: 3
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
    largest fix: belfry openings missing; added tower Gothic windows, nave rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/08001184/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 08001184 — Amboy United Brethren Church

21416 NE 399th St., Amboy, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `0d7cbe6b-15e2-4784-a577-cd63e27a36c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4532968, 45.9103662); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Late Gothic Revival wood shiplap church, concrete basement (raised 4 ft), cedar shingle roof, pointed triangular Gothic windows, replaced steeple with coursed shingle siding, louvered belfry, bellcast hip cap, north porch/stairs.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 17.8 x 15.3 m UV plan, fill 0.86, area 235 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: belfry openings missing; added tower Gothic windows, nave rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- Bellcast steeple cap simplified to hip
- Basement shown as foundation
