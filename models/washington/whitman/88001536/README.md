---
nrhp_ref: '88001536'
nrhp_refs_all:
- '88001536'
name: Steinke, Max, Barn
state: washington
county: Whitman
county_slug: whitman
city: St. John
address: Rt. 1, Box 130
gers_id: 185d859c-c3cd-4dfe-86dd-86932875b305
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -117.6747143
lat: 47.1155043
eave_height_m: 5.8
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001536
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
  footprint_mismatch: Dome approximated pyramid; 12-sided plan in footprint polygon
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40;
    largest fix: cupola finial missing; added finial, dome rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/88001536/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 88001536 — Steinke, Max, Barn

Rt. 1, Box 130, St. John, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `185d859c-c3cd-4dfe-86dd-86932875b305`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.6747143, 47.1155043); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Round barn dome roof ribs joined apex under 12-sided louvered wood cupola 16 ft diameter boxed flared eave, shorter rounder dome, dormer/ground wood doors, stalls/mangers interior; photo east view white round barn, dome, cupola, arched dormer, ground door.

Photo status: Photos p.1 viewed: east view, round dome barn, cupola.

Footprint: Overture 2026-12-16.0, 17.4 x 14.6 m UV plan, fill 0.97, area 247 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: cupola finial missing; added finial, dome rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Dome approximated pyramid
- 12-sided plan in footprint polygon
