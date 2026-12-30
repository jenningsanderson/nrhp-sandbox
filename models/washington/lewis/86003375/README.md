---
nrhp_ref: '86003375'
nrhp_refs_all:
- '86003375'
name: Birge, George E., House
state: washington
county: Lewis
county_slug: lewis
city: Centralia
address: 715 E St.
gers_id: 60417f48-2f59-4d0d-9b82-29d07e774ef8
status: finished
publishable: true
held_reason: null
lon: -122.9567383
lat: 46.7235922
eave_height_m: 8.2
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003375
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Fishscale/curvilinear ornament simplified; Rear additions in footprint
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
    largest fix: porch spindle rail missing; added rail, Queen Anne rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/86003375/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 86003375 — Birge, George E., House

715 E St., Centralia, Lewis County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `60417f48-2f59-4d0d-9b82-29d07e774ef8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9567383, 46.7235922); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Queen Anne 2.5-story wood frame rectangular Tenino sandstone foundation partial basement, clapboard endboards fishscale shingles decorative porch gables/posts curvilinear arches, pedimented entry porch stairs, small turret room trap door balcony, secondary gable bullseye, rear porch additions, spindle balustrade.

Photo status: Photos p.1 viewed: east facade, turret, porch arches, gables.

Footprint: Overture 2026-12-16.0, 14.7 x 8.7 m UV plan, fill 0.92, area 118 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch spindle rail missing; added rail, Queen Anne rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Fishscale/curvilinear ornament simplified
- Rear additions in footprint
