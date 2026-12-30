---
nrhp_ref: '06000135'
nrhp_refs_all:
- '06000135'
name: Farrell Building
state: washington
county: Clark
county_slug: clark
city: Camas
address: 305 NE 4th Ave.
gers_id: d711d548-ef7e-478e-949d-356f9dd00254
status: finished
publishable: true
held_reason: null
lon: -122.4049854
lat: 45.5856791
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000135
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: Angled storefront simplified; Awnings as canopy slab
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
    largest fix: storefront transom row missing; added transoms, upper rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/06000135/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 06000135 — Farrell Building

305 NE 4th Ave., Camas, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `d711d548-ef7e-478e-949d-356f9dd00254`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.4049854, 45.5856791); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Two-story Commercial Style concrete building, flat built-up roof behind simple parapet, angled western storefront, recessed aluminum storefront bays with transoms, upper windows; photo shows awnings and shingled upper walls at SW corner.

Photo status: Photos p.1 viewed: SW corner, storefront awnings, upper windows, parapet.

Footprint: Overture 2026-12-16.0, 30.7 x 15.8 m UV plan, fill 1.00, area 482 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: storefront transom row missing; added transoms, upper rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Angled storefront simplified
- Awnings as canopy slab
