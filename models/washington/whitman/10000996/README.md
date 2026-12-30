---
nrhp_ref: '10000996'
nrhp_refs_all:
- '10000996'
name: Ferguson, Florence, House
state: washington
county: Whitman
county_slug: whitman
city: Colfax
address: 504 N Mill St
gers_id: 3c9c756f-67be-4d4f-bc11-2554beace5f3
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -117.3630967
lat: 46.8850827
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000996.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000996.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000996
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Photos not digitized; Low-confidence match; Bow/box bays simplified flat
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30;
    largest fix: porch rail missing; added rail, Tudor rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/10000996/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 10000996 — Ferguson, Florence, House

504 N Mill St, Colfax, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `3c9c756f-67be-4d4f-bc11-2554beace5f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.3630967, 46.8850827); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Tudor Revival 2.5-story irregular rectangle 44x32 ft, steep side gable asphalt roof, black basalt veneer/clapboard/coursed shingle, two steep gabled dormers, tall tapered basalt chimney, covered side porch, recessed entrance sidelights, curved bow bay five windows, corbelled box bay casements, bargeboards.

Photo status: Photos PDF not digitized; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 18.2 x 10.7 m UV plan, fill 0.93, area 182 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, Tudor rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Photos not digitized
- Low-confidence match
- Bow/box bays simplified flat
