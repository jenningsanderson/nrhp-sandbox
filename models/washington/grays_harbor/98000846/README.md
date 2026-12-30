---
nrhp_ref: '98000846'
nrhp_refs_all:
- '98000846'
name: Lake Quinault Lodge
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Lake Quinault
address: South Shore Rd.
gers_id: 6abd524f-3e63-4588-a247-d96a647ab742
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex lodge footprint fill 0.45; ships held, quality noted.'
lon: -123.8482217
lat: 47.4669648
eave_height_m: 9.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000846
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex lodge footprint fill 0.45; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Complex footprint fill 0.45 wings/grounds; Hexagon simplified square tower; Photo distant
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
    largest fix: hexagon tower windows missing; added tower windows, lodge rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/98000846/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 98000846 — Lake Quinault Lodge

South Shore Rd., Lake Quinault, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `6abd524f-3e63-4588-a247-d96a647ab742`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8482217, 47.4669648); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Rustic Colonial Revival lodge wood frame cedar shingle walls/roof concrete foundation, two floors steep central roof, two projecting lake wings, dominant three-story hexagon pyramidal roof ambulatory around colossal stone chimney.

Photo status: Photos p.1 viewed: distant lodge/lake setting small; detail S7-led.

Footprint: Overture 2026-12-16.0, 66.5 x 40.4 m UV plan, fill 0.45, area 1215 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: hexagon tower windows missing; added tower windows, lodge rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex lodge footprint fill 0.45; ships held, quality noted.

## Gaps / inferred / unseen

- Complex footprint fill 0.45 wings/grounds
- Hexagon simplified square tower
- Photo distant
