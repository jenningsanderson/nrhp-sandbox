---
nrhp_ref: '76001897'
nrhp_refs_all:
- '76001897'
name: Olsen, Ben, House
state: washington
county: Lewis
county_slug: lewis
city: Vader
address: S end of D St.
gers_id: 2378ff52-8280-43be-80c2-436212a5343b
status: finished
publishable: true
held_reason: null
lon: -122.9558931
lat: 46.3965943
eave_height_m: 8.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001897
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Three gable wings simplified; Polygonal bay simplified tower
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: veranda rail missing; added rail, turret/gable rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/lewis/index.yaml
model_file: models/washington/lewis/76001897/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 76001897 — Olsen, Ben, House

S end of D St., Vader, Lewis County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `2378ff52-8280-43be-80c2-436212a5343b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.9558931, 46.3965943); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Queen Anne irregular balanced asymmetrical three gable wings, one-story polygonal bay corner turret pyramidal spire finial octagonal, shiplap corner boards shingle belt second floor, long veranda/balcony three sides; photo west front turret, gables, bay, porch.

Photo status: Photos p.1 viewed: west front elevation, turret/gables.

Footprint: Overture 2026-12-16.0, 15.6 x 10.7 m UV plan, fill 0.81, area 135 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: veranda rail missing; added rail, turret/gable rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Three gable wings simplified
- Polygonal bay simplified tower
