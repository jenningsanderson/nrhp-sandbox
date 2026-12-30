---
nrhp_ref: '91000645'
nrhp_refs_all:
- '91000645'
name: US Post Office--Hoquiam Main
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 620 Eighth St.
gers_id: eaa3be6b-eb34-4dd0-9522-d5fc0716f795
status: finished
publishable: true
held_reason: null
lon: -123.8879396
lat: 46.9747451
eave_height_m: 12.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000645
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Wings roofed at main eave; Glass marquee sidewalls simplified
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
    largest fix: bay pilasters missing; added pilasters, three-section rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/91000645/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000645 — US Post Office--Hoquiam Main

620 Eighth St., Hoquiam, Grays Harbor County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `eaa3be6b-eb34-4dd0-9522-d5fc0716f795`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8879396, 46.9747451); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Neoclassical/Art Deco post office three stories raised concrete foundation timber pilings, stucco over brick sandstone, facade three-bay centre single-bay wings, entry marquee glass sidewalls, granite steps sandstone buttresses, 12/12 sash transoms flat-arch extension bays.

Photo status: Photos p.1 viewed: stucco block, cornice, entry marquee, window grid.

Footprint: Overture 2026-12-16.0, 31.6 x 23.0 m UV plan, fill 0.83, area 603 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, three-section rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Wings roofed at main eave
- Glass marquee sidewalls simplified
