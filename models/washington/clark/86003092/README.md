---
nrhp_ref: '86003092'
nrhp_refs_all:
- '86003092'
name: Vancouver Telephone Building
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 112 W. Eleventh
gers_id: 89ca8962-da82-4d53-aa24-d5cc0f2ce0e8
status: finished
publishable: true
held_reason: null
lon: -122.6724005
lat: 45.6298119
eave_height_m: 9.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003092
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Terra cotta acanthus ornament simplified; Lead came casements as single panes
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
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: colossal pier rhythm missing; added bay pilasters, four-bay grid unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/86003092/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 86003092 — Vancouver Telephone Building

112 W. Eleventh, Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `89ca8962-da82-4d53-aa24-d5cc0f2ce0e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6724005, 45.6298119); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story telephone exchange reinforced concrete, buff brick veneer, terra cotta ornament/cornice, piers rise uninterrupted foundation to cornice like colossal fluted columns (south 5 piers/4 bays, west 6/5, east 4/5), paired casements lead cames, south entrance terra cotta acanthus surround/transom.

Photo status: Photos p.1 viewed: south facade, four arched upper bays, piers, central entrance, patterned parapet.

Footprint: Overture 2026-12-16.0, 23.6 x 19.6 m UV plan, fill 0.91, area 420 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: colossal pier rhythm missing; added bay pilasters, four-bay grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Terra cotta acanthus ornament simplified
- Lead came casements as single panes
