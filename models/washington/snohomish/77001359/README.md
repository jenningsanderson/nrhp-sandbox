---
nrhp_ref: '77001359'
nrhp_refs_all:
- '77001359'
name: McCabe Building
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 3120 Hewitt Ave.
gers_id: 62c5a97f-cf34-4812-b9df-77323333341c
status: finished
publishable: true
held_reason: null
lon: -122.1884905
lat: 47.9788274
eave_height_m: 7.8
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001359
quality:
  verdict: PASS
  score: 3.6
  mean: 3.6
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Missing historic cornice not reconstructed beyond parapet; Tavern/storefront alterations simplified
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
    largest fix: string-course/frieze read weak; added belt course, arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/77001359/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 77001359 — McCabe Building

3120 Hewitt Ave., Everett, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.60. GERS `62c5a97f-cf34-4812-b9df-77323333341c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.1884905, 47.9788274); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story brick masonry on rubble/concrete foundation, Romanesque arched ground openings, elongated second-story flat-arch double-hung windows with transoms, coffered frieze/rock-faced string course, missing corbelled cornice/parapet, east double Romanesque arch entrance with central column.

Photo status: Photos p.1 viewed: corner brick block, arched ground floor, tall upper windows, parapet.

Footprint: Overture 2026-12-16.0, 21.7 x 17.9 m UV plan, fill 1.00, area 389 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: string-course/frieze read weak; added belt course, arch rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 4.0, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 4.0, mean 3.60.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Missing historic cornice not reconstructed beyond parapet
- Tavern/storefront alterations simplified
