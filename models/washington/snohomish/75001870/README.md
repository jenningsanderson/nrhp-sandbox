---
nrhp_ref: '75001870'
nrhp_refs_all:
- '75001870'
name: Snohomish County Courthouse
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: Wetmore Ave. between Wall St. and Pacific Ave.
gers_id: a3577a8e-cb61-4388-b78a-018f17a6eca3
status: held
publishable: false
held_reason: 'Footprint fit 2.0: Overture footprint merges courthouse with modern annex/campus; ships held pending
  rematch/footprint split.'
lon: -122.2063276
lat: 47.977387
eave_height_m: 9.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001870
quality:
  verdict: HELD
  score: 3.0
  mean: 3.0
  held_reason: 'Footprint fit 2.0: Overture footprint merges courthouse with modern annex/campus; ships held pending
    rematch/footprint split.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint merges historic courthouse + modern annex/campus (fill 0.48, 4223 m2); Gold dome
    simplified to cone, clock face not fabricated; False curvilinear gables omitted
  gaps_count: 3
  judge_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  initial_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00;
    largest fix: clock-tower openings missing; added tower windows, facade rhythm unchanged. Dome simplified to
    cone.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/75001870/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001870 — Snohomish County Courthouse

Wetmore Ave. between Wall St. and Pacific Ave., Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.00. GERS `a3577a8e-cb61-4388-b78a-018f17a6eca3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2063276, 47.9773870); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Mission Revival courthouse: two stories, stucco over brick/hollow tile, 124 ft facade, central square clock tower flush with front rising above ridge to belfry/octagonal drum/gold stucco dome, hipped tile roof on brackets, end pavilions with tripartite windows and false curvilinear gables, north annex/corridor.

Photo status: Photos p.1 viewed: west front, central clock tower/dome, stucco wings, modern annex left merged in footprint.

Footprint: Overture 2026-12-16.0, 113.4 x 77.8 m UV plan, fill 0.48, area 4223 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: clock-tower openings missing; added tower windows, facade rhythm unchanged. Dome simplified to cone.

Initial scores (stage 3): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00.

Final scores (stage 5): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: Overture footprint merges courthouse with modern annex/campus; ships held pending rematch/footprint split.

## Gaps / inferred / unseen

- Footprint merges historic courthouse + modern annex/campus (fill 0.48, 4223 m2)
- Gold dome simplified to cone, clock face not fabricated
- False curvilinear gables omitted
