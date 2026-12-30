---
nrhp_ref: '05000365'
nrhp_refs_all:
- '05000365'
name: Hodgdon, Judge Charles W., House
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 717 Bluff
gers_id: e230b87c-58c5-4f46-a0bb-c84ee32acde5
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -123.8874835
lat: 46.9838105
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000365
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Bay windows simplified flat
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
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: porch rail missing; added rail, Foursquare rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/05000365/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 05000365 — Hodgdon, Judge Charles W., House

717 Bluff, Hoquiam, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `e230b87c-58c5-4f46-a0bb-c84ee32acde5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8874835, 46.9838105); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Craftsman American Foursquare two-story rectangular hip roof broad eaves exposed rafter tails, hip dormer main/NE, fir frame concrete foundation partial basement, weatherboard lower/shingle upper stringcourse, hipped entry porch, two-story/box bay windows 1/1 sash.

Photo status: Photos p.1 viewed: main facade, Foursquare hip/dormer, porch/bays.

Footprint: Overture 2026-12-16.0, 28.6 x 12.4 m UV plan, fill 0.78, area 276 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, Foursquare rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Bay windows simplified flat
