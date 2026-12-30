---
nrhp_ref: '85001942'
nrhp_refs_all:
- '85001942'
name: McTaggert, Lachlin, House
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 2240 L St.
gers_id: 8207f49b-93a5-48d6-9c1f-7d55fd4a1189
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -123.8941265
lat: 46.9782493
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001942
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Tuscan columns simplified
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
    largest fix: porch balustrade/rail missing; added rail, Foursquare rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/85001942/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85001942 — McTaggert, Lachlin, House

2240 L St., Hoquiam, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `8207f49b-93a5-48d6-9c1f-7d55fd4a1189`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8941265, 46.9782493); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: American Foursquare 2.5-story concrete foundation, hip roof shed dormer front exposed rafters, offset entry flat porch Tuscan columns balustrade, box massing low hip overhang central dormer; photo east/south elevations white house, porch/balcony, chimney.

Photo status: Photos p.1 viewed: east/south elevations, Foursquare, porch.

Footprint: Overture 2026-12-16.0, 15.3 x 11.2 m UV plan, fill 0.99, area 170 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch balustrade/rail missing; added rail, Foursquare rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Tuscan columns simplified
