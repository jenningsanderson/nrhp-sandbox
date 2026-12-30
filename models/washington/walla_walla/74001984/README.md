---
nrhp_ref: '74001984'
nrhp_refs_all:
- '74001984'
name: Dacres Hotel
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 4th and Main Sts.
gers_id: 8553fd4e-1975-4df5-b2b8-b1fbec5cb490
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -118.3419583
lat: 46.0653187
eave_height_m: 13.5
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001984.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001984.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001984
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Beveled corner in footprint if present; Rear balconies simplified
  gaps_count: 3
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
    largest fix: bay pilasters missing; added pilasters, hotel arch grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/74001984/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 74001984 — Dacres Hotel

4th and Main Sts., Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `8553fd4e-1975-4df5-b2b8-b1fbec5cb490`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3419583, 46.0653187); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Hotel beveled corner 4th/Main diagonal wall two windows wide foundation to parapet, balconies back second/third, partial basement brick/stone; photo NE/NW facades: 3-story corner hotel, arched windows, storefronts, cornice/parapet.

Photo status: Photos p.1 viewed: NE/NW front facades, corner hotel, arched grid.

Footprint: Overture 2026-12-16.0, 37.8 x 14.8 m UV plan, fill 1.00, area 558 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, hotel arch grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Beveled corner in footprint if present
- Rear balconies simplified
