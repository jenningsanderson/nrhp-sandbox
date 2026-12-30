---
nrhp_ref: 00001448
nrhp_refs_all:
- 00001448
name: Baumeister, Max, Building
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 27 W. Main
gers_id: 1cd19ce1-e1d3-4ac2-804f-dbed78fce70f
status: held
publishable: false
held_reason: 'Footprint fit 2.5: narrow footprint strip; ships held, quality noted.'
lon: -118.3399991
lat: 46.0661425
eave_height_m: 12.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001448
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.5: narrow footprint strip; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint narrow strip vs building depth; Pressed tin ornament simplified
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  initial_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.10;
    largest fix: tin facade pilasters missing; added bay pilasters, arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/00001448/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 00001448 — Baumeister, Max, Building

27 W. Main, Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `1cd19ce1-e1d3-4ac2-804f-dbed78fce70f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3399991, 46.0661425); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Italianate commercial, stone/brick foundation, brick party walls, Main facade wood stud decorative pressed tin/iron columns, upstairs offices five windows framing door; photo south: ornate 3-story tin facade, bay windows, storefront, parapet. Footprint narrow strip.

Photo status: Photos p.1 viewed: south facade, pressed tin, bays, storefront.

Footprint: Overture 2026-12-16.0, 37.0 x 6.9 m UV plan, fill 0.98, area 252 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: tin facade pilasters missing; added bay pilasters, arch rhythm unchanged.

Initial scores (stage 3): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: narrow footprint strip; ships held, quality noted.

## Gaps / inferred / unseen

- Footprint narrow strip vs building depth
- Pressed tin ornament simplified
