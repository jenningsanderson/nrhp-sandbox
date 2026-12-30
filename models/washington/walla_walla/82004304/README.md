---
nrhp_ref: '82004304'
nrhp_refs_all:
- '82004304'
name: Small-Elliott House
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 314 E. Poplar St.
gers_id: 148d41a3-e117-4837-aa08-a8467734f2b6
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -118.3316336
lat: 46.0673389
eave_height_m: 8.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004304
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Original Mansard not modelled, current hip used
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
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: porch rail missing; added rail, hip/dormer rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/82004304/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 82004304 — Small-Elliott House

314 E. Poplar St., Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `148d41a3-e117-4837-aa08-a8467734f2b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3316336, 46.0673389); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Frame three-story shiplap house originally crested Mansard roof removed replaced single hip roof shed dormers attic; photo NE/NW elevations broad hip roof, wraparound porch, chimney, regular windows.

Photo status: Photos p.1 viewed: NE/NW elevations, hip roof, porch.

Footprint: Overture 2026-12-16.0, 17.2 x 8.6 m UV plan, fill 0.99, area 147 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, hip/dormer rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Original Mansard not modelled, current hip used
