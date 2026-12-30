---
nrhp_ref: '74001987'
nrhp_refs_all:
- '74001987'
name: Memorial Building, Whitman College
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 345 Boyer Ave.
gers_id: cabe1d52-a9a9-4b04-bc6f-ea636f755800
status: finished
publishable: true
held_reason: null
lon: -118.3296022
lat: 46.0708582
eave_height_m: 13.5
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001987.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001987.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001987
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Cornice elevations varied simplified; Weathervane not fabricated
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: clock tower openings missing; added tower windows, dormer/hall grid unchanged. Clock face simplified.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/74001987/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 74001987 — Memorial Building, Whitman College

345 Boyer Ave., Walla Walla, Walla Walla County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `cabe1d52-a9a9-4b04-bc6f-ea636f755800`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3296022, 46.0708582); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Memorial hall brick, rock-faced stone foundation, red metal Spanish tile roof, flat entrance porch quadrangle, hipped dormer, five-story street bell/clock tower sandstone base brick pyramidal metal tile spire weathervane, massive stone arched portals, corbel table cornice, dormer arcades three round windows stone parapets.

Photo status: Photos p.1 viewed: tower detail south facade, clock tower, dormers, brick/stone.

Footprint: Overture 2026-12-16.0, 53.7 x 24.7 m UV plan, fill 0.79, area 1050 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: clock tower openings missing; added tower windows, dormer/hall grid unchanged. Clock face simplified.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Cornice elevations varied simplified
- Weathervane not fabricated
