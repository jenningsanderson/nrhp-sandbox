---
nrhp_ref: '91000659'
nrhp_refs_all:
- '91000659'
name: US Post Office--Vancouver Main
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 1211 Daniels
gers_id: 3f5cbe8c-804f-44e5-93eb-a60b4ec2a64c
status: finished
publishable: true
held_reason: null
lon: -122.6746305
lat: 45.6307189
eave_height_m: 9.8
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000659
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: One-story wings roofed at main eave; Fanlight/bas-relief simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: central pilaster/colonnade rhythm missing; added bay pilasters, seven-bay grid unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/91000659/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000659 — US Post Office--Vancouver Main

1211 Daniels, Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `3f5cbe8c-804f-44e5-93eb-a60b4ec2a64c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6746305, 45.6307189); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story buff brick post office raised basement, symmetrical seven-bay two-story central salient flanked by single-bay one-story wings, dentil frieze/cornice, fanlight stilted arch entry, brick pilasters/arch, 8/8 sash, sandstone panels, mail platform rear; photo shows colonnaded central block flat roof.

Photo status: Photos p.1 viewed: central colonnade, wings, flat roof, buff brick.

Footprint: Overture 2026-12-16.0, 31.7 x 23.0 m UV plan, fill 0.89, area 653 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central pilaster/colonnade rhythm missing; added bay pilasters, seven-bay grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- One-story wings roofed at main eave
- Fanlight/bas-relief simplified
