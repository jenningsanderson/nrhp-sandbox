---
nrhp_ref: '75001846'
nrhp_refs_all:
- '75001846'
name: Smith, Nat, House
state: washington
county: Cowlitz
county_slug: cowlitz
city: Kelso
address: 110 W. Grant St.
gers_id: 02ca3e50-22c7-4f46-b9b5-0fbe04ed8ae4
status: finished
publishable: true
held_reason: null
lon: -122.9165945
lat: 46.1463077
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001846
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Hip/gable wings simplified to pyramid + dormer; Turnings/shingle patterns simplified
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: porch rail missing; added rail, ornate rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/75001846/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001846 — Smith, Nat, House

110 W. Grant St., Kelso, Cowlitz County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `02ca3e50-22c7-4f46-b9b5-0fbe04ed8ae4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9165945, 46.1463077); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Full two-story balloon frame on fieldstone, central 25 ft cube high pyramidal roof, projecting hip/gable wings, decorated gable ends shingle patterns/apex embellishments/brackets, bevelled bay, intricate porch turnings/posts/brackets, rear hip addition; photo south facade ornate gable, porch, bay window.

Photo status: Photos p.1 viewed: south facade, decorated gable, porch, bay.

Footprint: Overture 2026-12-16.0, 17.7 x 10.8 m UV plan, fill 0.94, area 179 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, ornate rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Hip/gable wings simplified to pyramid + dormer
- Turnings/shingle patterns simplified
