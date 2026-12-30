---
nrhp_ref: '91000646'
nrhp_refs_all:
- '91000646'
name: US Post Office--Kelso Main
state: washington
county: Cowlitz
county_slug: cowlitz
city: Kelso
address: 304 Academy St.
gers_id: 633e45d7-147d-419c-89ab-7e220c1aec33
status: finished
publishable: true
held_reason: null
lon: -122.9098005
lat: 46.1452063
eave_height_m: 6.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000646
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Rear platform/loading simplified canopy; Mural interior not modelled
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
    largest fix: bay pilasters missing; added pilasters, arched seven-bay rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/91000646/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000646 — US Post Office--Kelso Main

304 Academy St., Kelso, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `633e45d7-147d-419c-89ab-7e220c1aec33`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9098005, 46.1452063); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Post office symmetrical horizontal facade recessed five-bay centre + single-bay wings, Tuscan architrave entry, semicircular arched window bays 8/8 sash fan/brick arch, brick basement, flat metal platform roof rear loading doors/windows, chimney.

Photo status: Photos p.1 viewed: brick horizontal block, arched windows, flat roof, platform canopy left.

Footprint: Overture 2026-12-16.0, 34.5 x 17.5 m UV plan, fill 1.00, area 603 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, arched seven-bay rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Rear platform/loading simplified canopy
- Mural interior not modelled
