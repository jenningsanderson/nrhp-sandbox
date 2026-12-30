---
nrhp_ref: '87001187'
nrhp_refs_all:
- '87001187'
name: Evergreen Mountain Lookout
state: washington
county: Snohomish
county_slug: snohomish
city: Skykomish
address: Skykomish Ranger District on SW ridgecrest of Evergreen Mountain
gers_id: be1ca23b-c56d-4247-81bb-145b2fc71fe4
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -121.2646524
lat: 47.8365166
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001187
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
  footprint_mismatch: Footprint 7.8x6.3 m larger than 14 ft cab (deck/rock outline suspected); Rock/terrain not
    modelled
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
    largest fix: ridge flashing/finial missing; added finial at pyramid apex, window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/87001187/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 87001187 — Evergreen Mountain Lookout

Skykomish Ranger District on SW ridgecrest of Evergreen Mountain, Skykomish, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `be1ca23b-c56d-4247-81bb-145b2fc71fe4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.2646524, 47.8365166); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story single-room 14x14 ft wood-frame Forest Service lookout cabin, standard 1932 plans, pyramidal cedar-shingle roof with galvanized ridge flashing, windows all around.

Photo status: Photos p.1 viewed: square lookout cab on rock, pyramidal roof, wraparound windows, SW elevation.

Footprint: Overture 2026-12-16.0, 7.8 x 6.3 m UV plan, fill 0.99, area 49 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: ridge flashing/finial missing; added finial at pyramid apex, window rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint 7.8x6.3 m larger than 14 ft cab (deck/rock outline suspected)
- Rock/terrain not modelled
