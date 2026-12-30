---
nrhp_ref: '78002737'
nrhp_refs_all:
- '78002737'
name: Hidden Houses
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 100 and 110 W. 13th St.
gers_id: 3c2e2e91-bcaa-4626-a4e1-a91ac461a999
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.672443
lat: 45.6312693
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002737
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
  footprint_mismatch: Only matched house modelled; second house/barn/shed separate; Which Hidden house footprint
    represents is inferred
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: porch rail missing; added rail, square rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/78002737/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 78002737 — Hidden Houses

100 and 110 W. 13th St., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `3c2e2e91-bcaa-4626-a4e1-a91ac461a999`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6724430, 45.6312693); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two Hidden houses + brick barn/buggy shed; matched footprint is one essentially square two-story house with steeply pitched pyramidal roof, asymmetrical plan/roof, porch on short wood columns/brick piers, chimneys, dormers.

Photo status: Photos p.1 viewed: Foster house left, Lowell house right from 13th/Main, porches, steep roofs, chimneys.

Footprint: Overture 2026-12-16.0, 11.8 x 11.1 m UV plan, fill 1.00, area 130 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, square rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Only matched house modelled; second house/barn/shed separate
- Which Hidden house footprint represents is inferred
