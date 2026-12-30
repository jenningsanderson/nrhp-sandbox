---
nrhp_ref: '99001461'
nrhp_refs_all:
- '99001461'
name: Marcus Whitman Hotel
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 107 N. Second Ave.
gers_id: f9cb0732-6806-4379-ad37-2bf58db93960
status: held
publishable: false
held_reason: 'Footprint fit 2.0: merged low-confidence hotel complex footprint; ships held, quality noted.'
lon: -118.341019
lat: 46.0677695
eave_height_m: 24.5
total_height_m: 25.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001461.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001461.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001461
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.0: merged low-confidence hotel complex footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence merged footprint fill 0.55 includes motel/parking; Urns/cornice ornament simplified
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10;
    largest fix: tower windows missing; added tower windows, hotel grid unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/99001461/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 99001461 — Marcus Whitman Hotel

107 N. Second Ave., Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `f9cb0732-6806-4379-ad37-2bf58db93960`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3410190, 46.0677695); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Italian Renaissance hotel reinforced concrete buff tapestry brick cast stone, flat roof embellished cornice urns, belt courses columns pilasters tile accents, eleven stories: seven-story base, tower floors 8-11, two-story penthouse pyramidal tile roof, one-story west dining wing, later restaurant/motel additions.

Photo status: Photos p.1 viewed: aerial NW, tower hotel block, penthouse, wings/additions.

Footprint: Overture 2026-12-16.0, 88.7 x 88.7 m UV plan, fill 0.55, area 4367 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: tower windows missing; added tower windows, hotel grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: merged low-confidence hotel complex footprint; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence merged footprint fill 0.55 includes motel/parking
- Urns/cornice ornament simplified
