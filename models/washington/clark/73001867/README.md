---
nrhp_ref: '73001867'
nrhp_refs_all:
- '73001867'
name: Slocum House
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 605 Esther St.
gers_id: 30b3ea99-5e0b-46a2-ae6f-d75b17bdada8
status: held
publishable: false
held_reason: 'Footprint fit 2.0: footprint far larger than historic house; ships held pending rematch.'
lon: -122.6756145
lat: 45.635273
eave_height_m: 8.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001867.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001867.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001867
quality:
  verdict: HELD
  score: 3.1
  mean: 3.1
  held_reason: 'Footprint fit 2.0: footprint far larger than historic house; ships held pending rematch.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint 1054 m2 merges house with larger complex; Octagonal projection simplified to cupola
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.1
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10;
    largest fix: porch rail missing; added rail, Italianate rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/73001867/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 73001867 — Slocum House

605 Esther St., Vancouver, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.10. GERS `30b3ea99-5e0b-46a2-ae6f-d75b17bdada8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6756145, 45.6352730); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Multi-story wood frame residence hip+gable roof, veranda porch around half perimeter, asymmetrical plan/elevation, octagonal corner projection forming octagonal cupola; photo: Italianate bracketed eaves, tall windows, wraparound porch columns, cupola, gable wing. Footprint 1054 m2 far larger than house.

Photo status: Photos p.1 viewed: from south, wraparound porch, cupola, bracketed hip/gable roof.

Footprint: Overture 2026-12-16.0, 31.5 x 37.3 m UV plan, fill 0.90, area 1054 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, Italianate rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.10.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: footprint far larger than historic house; ships held pending rematch.

## Gaps / inferred / unseen

- Footprint 1054 m2 merges house with larger complex
- Octagonal projection simplified to cupola
