---
nrhp_ref: '73001887'
nrhp_refs_all:
- '73001887'
name: Carnegie, Andrew, Library
state: washington
county: Snohomish
county_slug: snohomish
city: Edmonds
address: 118 5th Ave., N.
gers_id: 0c951609-4b25-4cf8-9988-c77d602c3d04
status: held
publishable: false
held_reason: 'Footprint fit 2.0: Overture trapezoid far larger/more slanted than nomination/photo library; ships
  held with quality noted pending rematch review.'
lon: -122.3768767
lat: 47.8107487
eave_height_m: 7.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001887
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.0: Overture trapezoid far larger/more slanted than nomination/photo library; ships
    held with quality noted pending rematch review.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint is a large trapezoid (924 m2) vs compact library in photo; additions/merged outline
    suspected, footprint fit held; Skylight/Tiffany fanlight simplified; Front orientation uncertain against slanted
    west edge
  gaps_count: 3
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  initial_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10;
    largest fix: buff corner emphasis was weak; added quoin strips at footprint corners, arched rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/73001887/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 73001887 — Carnegie, Andrew, Library

118 5th Ave., N., Edmonds, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `0c951609-4b25-4cf8-9988-c77d602c3d04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.3768767, 47.8107487); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story Edwardian Carnegie library: concrete scored as masonry to second story, red pressed brick above, buff brick corner insets and arch caps, wide concrete stair to second-floor west entry, tall arched windows, wide arched entrance with Tiffany fanlight, copper roof with large skylight.

Photo status: Photos p.1 viewed: symmetrical arched front, central stair/door, buff quoins, low hipped/flat roofline.

Footprint: Overture 2026-12-16.0, 36.6 x 33.2 m UV plan, fill 0.75, area 918 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: buff corner emphasis was weak; added quoin strips at footprint corners, arched rhythm unchanged.

Initial scores (stage 3): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: Overture trapezoid far larger/more slanted than nomination/photo library; ships held with quality noted pending rematch review.

## Gaps / inferred / unseen

- Footprint is a large trapezoid (924 m2) vs compact library in photo; additions/merged outline suspected, footprint fit held
- Skylight/Tiffany fanlight simplified
- Front orientation uncertain against slanted west edge
