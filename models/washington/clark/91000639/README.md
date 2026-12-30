---
nrhp_ref: '91000639'
nrhp_refs_all:
- '91000639'
name: US Post Office--Camas Main
state: washington
county: Clark
county_slug: clark
city: Camas
address: 440 NE. Fifth Ave.
gers_id: a91889f9-f58d-4d5b-b0c5-b38a10f6311c
status: finished
publishable: true
held_reason: null
lon: -122.4039668
lat: 45.5865018
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000639
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: true
  footprint_mismatch: Flat rear roof simplified under front gable; Sculpted eagle not fabricated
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
    largest fix: cupola openings missing; added tower/cupola windows via tower-win fix proxy, five-bay rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/91000639/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000639 — US Post Office--Camas Main

440 NE. Fifth Ave., Camas, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `a91889f9-f58d-4d5b-b0c5-b38a10f6311c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4039668, 45.5865018); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Colonial Revival one-story red brick post office on raised basement, five-bay facade two flat-arched window bays each side of centred round-arched entry, stone lintels/sills, 12/12 sash, copper gable roof front with square wood cupola, flat rear roof behind parapet, stone watertable, frieze/dentil cornice, chimney, loading vestibule rear.

Photo status: Photos p.1 viewed: brick facade, arched entry, cupola, hip/gable roof, flagpole.

Footprint: Overture 2026-12-16.0, 27.8 x 19.3 m UV plan, fill 0.84, area 453 m2. Match confidence: medium; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: cupola openings missing; added tower/cupola windows via tower-win fix proxy, five-bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Flat rear roof simplified under front gable
- Sculpted eagle not fabricated
