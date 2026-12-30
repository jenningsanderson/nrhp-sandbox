---
nrhp_ref: '89002097'
nrhp_refs_all:
- '89002097'
name: Walla Walla Valley Traction Company Car Barn
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 1102 W. Cherry
gers_id: e2b2dab1-b810-46ca-813e-e96cd682e079
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -118.3575408
lat: 46.0677642
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002097
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint wider than 60 ft facade, additions merged; Tracks not modelled
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: car-barn sign band missing; added band (lettering not fabricated), door rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/89002097/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 89002097 — Walla Walla Valley Traction Company Car Barn

1102 W. Cherry, Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `e2b2dab1-b810-46ca-813e-e96cd682e079`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3575408, 46.0677642); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Utilitarian car barn rectangular one-story ~60 ft south entry facade, nearly 150 ft side walls, tan brick common bond concrete foundation composition roof; photo south/west: long low brick barn, shallow gable roof, large entry doors/windows, tracks foreground.

Photo status: Photos p.1 viewed: front south/west side, car barn doors, tracks.

Footprint: Overture 2026-12-16.0, 48.5 x 39.1 m UV plan, fill 0.99, area 1880 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: car-barn sign band missing; added band (lettering not fabricated), door rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint wider than 60 ft facade, additions merged
- Tracks not modelled
