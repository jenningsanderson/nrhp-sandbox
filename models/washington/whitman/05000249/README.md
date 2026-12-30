---
nrhp_ref: 05000249
nrhp_refs_all:
- 05000249
name: Holy Trinity Episcopal Church
state: washington
county: Whitman
county_slug: whitman
city: Palouse
address: 105 E. Alder St.
gers_id: 2bc86fdb-a610-4a72-af2c-fd072a9a790b
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence smaller footprint; ships held, quality noted.'
lon: -117.0766988
lat: 46.912013
eave_height_m: 5.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000249
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence smaller footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence/smaller footprint; Buttresses/trefoil simplified; Cross not fabricated as statue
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
    largest fix: eave brackets/buttress emphasis added; Gothic rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/05000249/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 05000249 — Holy Trinity Episcopal Church

105 E. Alder St., Palouse, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `2bc86fdb-a610-4a72-af2c-fd072a9a790b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.0766988, 46.9120130); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Gothic wood church weatherboard/shingle, shake gable roof peak 25 ft 7 in, sanctuary 32x19 ft, trinity/Gothic arch windows trefoil tops, buttressed walls, corbelled brick chimney east 14 ft, entry vestibule double door, cross gable; footprint 82 m2 smaller than sanctuary.

Photo status: Photos p.1 viewed: north entry elevation, steep gable, double door, cross motif.

Footprint: Overture 2026-12-16.0, 11.9 x 7.0 m UV plan, fill 1.00, area 82 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: eave brackets/buttress emphasis added; Gothic rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence smaller footprint; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence/smaller footprint
- Buttresses/trefoil simplified
- Cross not fabricated as statue
