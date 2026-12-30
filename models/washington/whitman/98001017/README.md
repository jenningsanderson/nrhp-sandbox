---
nrhp_ref: '98001017'
nrhp_refs_all:
- '98001017'
name: Pullman High School
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: 115 NW State St.
gers_id: 07d7254c-fd1f-4b22-b74d-f195e83edf85
status: held
publishable: false
held_reason: 'Footprint fit 2.5: complex school footprint fill 0.57; ships held, quality noted.'
lon: -117.1833313
lat: 46.7309067
eave_height_m: 13.5
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001017
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: complex school footprint fill 0.57; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Complex footprint fill 0.57 additions as one mass; Tudor entrance obliterated/simplified
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: buttress pier rhythm missing; added bay pilasters, classroom grid unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/98001017/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 98001017 — Pullman High School

115 NW State St., Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `07d7254c-fd1f-4b22-b74d-f195e83edf85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1833313, 46.7309067); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Brick high school 1929 unit + 1953 addition, Tudor arched entrance terra cotta heightened parapet (obliterated by addition), detailed cornice/parapet, geometric brick/buttress-like piers copings accenting nine window bays; photo east facade long multi-story brick school, regular windows, parapet.

Photo status: Photos p.1 viewed: east facade, long brick school, window grid.

Footprint: Overture 2026-12-16.0, 68.2 x 43.4 m UV plan, fill 0.57, area 1690 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: buttress pier rhythm missing; added bay pilasters, classroom grid unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 2.5, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: complex school footprint fill 0.57; ships held, quality noted.

## Gaps / inferred / unseen

- Complex footprint fill 0.57 additions as one mass
- Tudor entrance obliterated/simplified
