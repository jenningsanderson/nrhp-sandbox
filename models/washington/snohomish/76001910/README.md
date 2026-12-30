---
nrhp_ref: '76001910'
nrhp_refs_all:
- '76001910'
name: Indian Shaker Church
state: washington
county: Snohomish
county_slug: snohomish
city: Marysville
address: W of Marysville, Tulalip Reservation, N. Meridan Ave.
gers_id: f9909582-8147-459d-b0ee-935c3c247adc
status: held
publishable: false
held_reason: 'Footprint fit 2.5: footprint merges nave + north addition; ships held, quality noted.'
lon: -122.2320244
lat: 48.0422195
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001910
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: footprint merges nave + north addition; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint includes north addition (fill 0.70), roofed as one gable; Open timber bell frame
    simplified to flat tower cap; Cross in photo not modelled as separate geometry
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
    largest fix: bell-tower opening/cross silhouette missing; added tower windows (cross not fabricated as geometry
    beyond finial check), nave rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/76001910/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 76001910 — Indian Shaker Church

W of Marysville, Tulalip Reservation, N. Meridan Ave., Marysville, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `f9909582-8147-459d-b0ee-935c3c247adc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2320244, 48.0422195); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Frame church rectangular 48x28 ft east-west, post-on-stone foundation, shiplap siding, 8x10 ft projecting west bell tower sheltering entrance, tower above ridge with open timber bell framework, east prayer alcove, north shed dining/kitchen addition.

Photo status: Photos p.1 viewed: west front tower with cross, gabled nave, side addition, shiplap walls.

Footprint: Overture 2026-12-16.0, 27.3 x 23.1 m UV plan, fill 0.70, area 443 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bell-tower opening/cross silhouette missing; added tower windows (cross not fabricated as geometry beyond finial check), nave rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: footprint merges nave + north addition; ships held, quality noted.

## Gaps / inferred / unseen

- Footprint includes north addition (fill 0.70), roofed as one gable
- Open timber bell frame simplified to flat tower cap
- Cross in photo not modelled as separate geometry
