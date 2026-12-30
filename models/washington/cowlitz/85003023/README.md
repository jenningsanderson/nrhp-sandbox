---
nrhp_ref: '85003023'
nrhp_refs_all:
- '85003023'
name: Sevier and Weed Building
state: washington
county: Cowlitz
county_slug: cowlitz
city: Longview
address: 1266 Twelfth Ave.
gers_id: a38e0f2f-62e4-401b-8d24-6411f74f7b30
status: finished
publishable: true
held_reason: null
lon: -122.9328435
lat: 46.136438
eave_height_m: 8.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003023
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Large footprint may include rear additions; Stucco lintels simplified to bands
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
    largest fix: arcade pilasters missing; added bay pilasters, apartment grid unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003023/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003023 — Sevier and Weed Building

1266 Twelfth Ave., Longview, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `a38e0f2f-62e4-401b-8d24-6411f74f7b30`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9328435, 46.1364380); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story Classical Revival commercial, arcaded ground story post/lintel, second-story apartments horizontal sill/lintel/cornice, stucco panelized lintels/kickplates brick trim, plate glass store windows metal mullions; photo corner block brick, storefronts, upper band windows.

Photo status: Photos p.1 viewed: north/west elevations, corner storefronts, upper windows.

Footprint: Overture 2026-12-16.0, 37.8 x 31.1 m UV plan, fill 1.00, area 1170 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: arcade pilasters missing; added bay pilasters, apartment grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Large footprint may include rear additions
- Stucco lintels simplified to bands
