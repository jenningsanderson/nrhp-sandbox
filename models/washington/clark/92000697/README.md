---
nrhp_ref: '92000697'
nrhp_refs_all:
- '92000697'
name: Glenwood School
state: washington
county: Clark
county_slug: clark
city: Glenwood
address: Jct. of NE. 87th Ave. and NE. 134th St., SE corner
gers_id: 29bbc3f4-30a4-43b7-8511-a25571e9d61d
status: held
publishable: false
held_reason: 'Footprint fit 1.5: matched footprint far smaller than nomination school; ships held pending rematch.'
lon: -122.583035
lat: 45.7181799
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000697
quality:
  verdict: HELD
  score: 2.8
  mean: 2.8
  held_reason: 'Footprint fit 1.5: matched footprint far smaller than nomination school; ships held pending rematch.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint 25 m2 vs 40x50 ft T school: wrong/partial footprint; T-plan wings cannot be read
    at this footprint scale'
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 1.5
    mean: 2.8
  initial_scores:
    massing: 2.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 1.5
    mean: 2.8
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.0, features 3.5, materials 3.5, footprint fit 1.5, mean 2.80;
    largest fix: belfry finial missing; added finial, window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/92000697/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 92000697 — Glenwood School

Jct. of NE. 87th Ave. and NE. 134th St., SE corner, Glenwood, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.80. GERS `29bbc3f4-30a4-43b7-8511-a25571e9d61d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.5830350, 45.7181799); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Classical Revival T-shaped school ~40x50 ft, two gabled classroom wings at right angles, drop siding/cornerboards, tall banded windows with hoods, open porch shed roof knee braces, square bay, pedimented gables, belfry. Matched footprint is only 25 m2, far smaller than school.

Photo status: Photos p.1 viewed: T school, gable wings, belfry, porch, tall windows.

Footprint: Overture 2026-12-16.0, 5.6 x 4.7 m UV plan, fill 0.96, area 25 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: belfry finial missing; added finial, window rhythm unchanged.

Initial scores (stage 3): massing 2.5, openings 3.0, features 3.5, materials 3.5, footprint fit 1.5, mean 2.80.

Final scores (stage 5): massing 2.5, openings 3.0, features 3.5, materials 3.5, footprint fit 1.5, mean 2.80.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 1.5: matched footprint far smaller than nomination school; ships held pending rematch.

## Gaps / inferred / unseen

- Footprint 25 m2 vs 40x50 ft T school: wrong/partial footprint
- T-plan wings cannot be read at this footprint scale
