---
nrhp_ref: '73001882'
nrhp_refs_all:
- '73001882'
name: Claquato Church
state: washington
county: Lewis
county_slug: lewis
city: Claquato
address: Off WA 12
gers_id: b5529c68-2492-4ea4-8741-d8061e5cf01a
status: finished
publishable: true
held_reason: null
lon: -123.0216653
lat: 46.6425926
eave_height_m: 4.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001882
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: S7 sparse, form photo-led
  gaps_count: 1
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: belfry openings missing; added tower windows, nave rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/73001882/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 73001882 — Claquato Church

Off WA 12, Claquato, Lewis County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `b5529c68-2492-4ea4-8741-d8061e5cf01a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.0216653, 46.6425926); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Small wood church; S7 digest sparse. Photo NE view: white clapboard nave gable roof, entry vestibule, square belfry/cupola with arched openings pyramidal cap, tall narrow windows, chimney.

Photo status: Photos p.1 viewed: looking NE, church nave, belfry, entry.

Footprint: Overture 2026-12-16.0, 10.6 x 7.1 m UV plan, fill 1.00, area 75 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: belfry openings missing; added tower windows, nave rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- S7 sparse, form photo-led
