---
nrhp_ref: '88000117'
nrhp_refs_all:
- '88000117'
name: Green Mountain Lookout
state: washington
county: Snohomish
county_slug: snohomish
city: Darrington
address: Darrington Ranger District
gers_id: 610aa956-dacc-4dc5-b023-a703795be42a
status: finished
publishable: true
held_reason: null
lon: -121.2386565
lat: 48.2915378
eave_height_m: 2.8
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000117
quality:
  verdict: PASS
  score: 3.6
  mean: 3.6
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Balcony/walkway and rock not modelled; Footprint matches 14 ft cab closely
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 4.0
    mean: 3.6
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 4.0
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 4.0, mean 3.60;
    largest fix: hip apex detail missing; added finial, fenestration unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/88000117/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 88000117 — Green Mountain Lookout

Darrington Ranger District, Darrington, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.60. GERS `610aa956-dacc-4dc5-b023-a703795be42a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.2386565, 48.2915378); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story single-room 14x14 ft wood-frame L-4 lookout, revised hipped roof configuration, transitional fenestration, wraparound windows, small square cab.

Photo status: Photos pp.1-2 viewed: tiny cab on peak, hip roof, balcony/walkway, south/west elevations.

Footprint: Overture 2026-12-16.0, 4.3 x 4.3 m UV plan, fill 1.00, area 18 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: hip apex detail missing; added finial, fenestration unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 4.0, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 4.0, mean 3.60.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Balcony/walkway and rock not modelled
- Footprint matches 14 ft cab closely
