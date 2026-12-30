---
nrhp_ref: '14000165'
nrhp_refs_all:
- '14000165'
name: Clark County Courthouse
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 1200 Franklin St.
gers_id: 4f26528d-8e8d-47cd-8ec1-f410319c5be3
status: finished
publishable: true
held_reason: null
lon: -122.6776922
lat: 45.630371
eave_height_m: 18.5
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000165
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; Bronze sculpture/lanterns/lettering not fabricated; Light well/fire
    stair simplified
  gaps_count: 3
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
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: vertical spandrel/pilaster rhythm missing; added bay pilasters, window grid unchanged. Sculpture
    not fabricated.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/14000165/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 14000165 — Clark County Courthouse

1200 Franklin St., Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `4f26528d-8e8d-47cd-8ec1-f410319c5be3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6776922, 45.6303710); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: PWA Moderne/Art Deco five-story concrete courthouse + raised basement, flat built-up roof, plain concrete with vertical angular spandrel panels, bronze lanterns/transom/sculpture over east entrance, enclosed portal, concrete steps/wing walls, bas-relief lettering north/south.

Photo status: Photos PDF not digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 30.3 x 57.9 m UV plan, fill 0.87, area 1522 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: vertical spandrel/pilaster rhythm missing; added bay pilasters, window grid unchanged. Sculpture not fabricated.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- Bronze sculpture/lanterns/lettering not fabricated
- Light well/fire stair simplified
