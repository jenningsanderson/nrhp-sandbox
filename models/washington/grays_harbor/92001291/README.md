---
nrhp_ref: '92001291'
nrhp_refs_all:
- '92001291'
name: Mickelson, Ole, Cabin
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Quinault
address: Lot 46, S shore Lake Quinault, between Willaby Cr. and Falls Cr.
gers_id: 4472a1bb-70b6-4434-b405-d7bd18ece0f2
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence smaller footprint; ships held, quality noted.'
lon: -123.854527
lat: 47.4645702
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001291
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence smaller footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence/smaller footprint; Waterfront wing/slope simplified; Log siding approximated
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.0
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20;
    largest fix: porch rail missing; added rail, log rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/92001291/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 92001291 — Mickelson, Ole, Cabin

Lot 46, S shore Lake Quinault, between Willaby Cr. and Falls Cr., Quinault, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `4472a1bb-70b6-4434-b405-d7bd18ece0f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8545270, 47.4645702); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Rustic log-siding cabin side gable ~40 ft south/north, 25 ft sides, two-story waterfront wing lower ground story slope, wood frame concrete block foundation, brick chimney rear addition, log-effect siding; photo south facade log walls, gable/dormer, porch entry, chimney. Footprint 56 m2 smaller.

Photo status: Photos p.1 viewed: south facade NW, log cabin, gable, chimney.

Footprint: Overture 2026-12-16.0, 8.6 x 6.5 m UV plan, fill 1.00, area 56 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, log rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence smaller footprint; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence/smaller footprint
- Waterfront wing/slope simplified
- Log siding approximated
