---
nrhp_ref: 07000934
nrhp_refs_all:
- 07000934
name: Masonic Temple--Hoquiam
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 510 8th St.
gers_id: e28d8edc-62a0-458e-aed8-df83ee328bb8
status: finished
publishable: true
held_reason: null
lon: -123.8884287
lat: 46.9768852
eave_height_m: 11.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000934
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Photos not digitized; Teutonic cross cornice simplified band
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
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: bay pilasters missing; added pilasters, temple grid unchanged. Crosses not fabricated.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/07000934/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 07000934 — Masonic Temple--Hoquiam

510 8th St., Hoquiam, Grays Harbor County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `e28d8edc-62a0-458e-aed8-df83ee328bb8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8884287, 46.9768852); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Beaux Arts Masonic Temple concrete frame raked Rugby brick common bond, grand K Street entrance surround lodge/ballroom second floor, parapet cast stone cornice Teutonic crosses decorative brickwork.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 31.3 x 12.3 m UV plan, fill 0.95, area 364 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, temple grid unchanged. Crosses not fabricated.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- Teutonic cross cornice simplified band
