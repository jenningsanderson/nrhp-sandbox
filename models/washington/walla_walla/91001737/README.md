---
nrhp_ref: '91001737'
nrhp_refs_all:
- '91001737'
name: Washington School
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 501 N. Cayuse
gers_id: 356e1c9c-4e29-48fd-a171-defb9574232c
status: finished
publishable: true
held_reason: null
lon: -118.3517098
lat: 46.0680987
eave_height_m: 11.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001737
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Annex in footprint; Modillions simplified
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
    largest fix: belfry tower windows missing; added tower windows, school grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/91001737/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91001737 — Washington School

501 N. Cayuse, Walla Walla, Walla Walla County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `356e1c9c-4e29-48fd-a171-defb9574232c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3517098, 46.0680987); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Romanesque Revival two-story brick school daylight basement stone foundation, rectangular central side pavilions, engaged monumental front tower full story above block steep pyramidal roof belfry round-arch louvers, medium hip roof boxed eaves modillions, brown brick sandstone trim frieze/cornice, arched portals voussoirs, dormer/chimneys corbelled caps, annex south.

Photo status: Photos p.1 viewed: east facade/north side SE, tower, hip roof, chimneys.

Footprint: Overture 2026-12-16.0, 27.2 x 32.0 m UV plan, fill 0.92, area 797 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: belfry tower windows missing; added tower windows, school grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Annex in footprint
- Modillions simplified
