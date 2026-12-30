---
nrhp_ref: '84004010'
nrhp_refs_all:
- '84004010'
name: U.S. National Bank Building
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 601 Main St.
gers_id: 4491bedc-ed42-49cd-9a48-74efe001d89b
status: finished
publishable: true
held_reason: null
lon: -122.671357
lat: 45.6258578
eave_height_m: 17.5
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84004010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84004010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84004010
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Terra cotta ornament simplified; Corner chamfer in footprint only if present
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
    largest fix: bay pilaster rhythm missing; added pilasters, office grid unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/84004010/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 84004010 — U.S. National Bank Building

601 Main St., Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `4491bedc-ed42-49cd-9a48-74efe001d89b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6713570, 45.6258578); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Steel-frame bank/office clad cream brick, cast stone/terra cotta, storefront base, repetitive office stories, attic story with brick frieze/projected cast-stone cornice, narrow centre bay paired sash; photo: 5-story corner block, regular windows, ground banking/storefronts, cornice.

Photo status: Photos p.1 viewed: west/south facades facing NE, corner entrance, cornice, window grid.

Footprint: Overture 2026-12-16.0, 30.7 x 16.0 m UV plan, fill 1.00, area 492 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilaster rhythm missing; added pilasters, office grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Terra cotta ornament simplified
- Corner chamfer in footprint only if present
