---
nrhp_ref: '75001843'
nrhp_refs_all:
- '75001843'
name: Lancaster, Judge Columbia, House
state: washington
county: Clark
county_slug: clark
city: Ridgefield
address: N of Ridgefield on Lancaster Rd.
gers_id: ff0a8250-d260-4265-9fae-3701e20cb74c
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.7490736
lat: 45.8631302
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001843
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Two-story portico simplified to one-story porch + balcony rail; South wing addition in footprint
    polygon
  gaps_count: 2
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  initial_scores:
    massing: 3.5
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: balcony rail missing; added rail at porch edge, portico rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/75001843/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 75001843 — Lancaster, Judge Columbia, House

N of Ridgefield on Lancaster Rd., Ridgefield, Clark County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `ff0a8250-d260-4265-9fae-3701e20cb74c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.7490736, 45.8631302); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: House main wing medium gable cedar roof east-west, centred north two-story portico four wood box columns each floor supporting full-width second balcony and gable roof, main entrance + balcony door/transom, perpendicular south wing/addition, fanlight, shed kitchen addition, chimney.

Photo status: Photos p.1 viewed: north facade, two-story portico/balcony, gable roof, chimney.

Footprint: Overture 2026-12-16.0, 23.5 x 13.0 m UV plan, fill 0.83, area 254 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: balcony rail missing; added rail at porch edge, portico rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Two-story portico simplified to one-story porch + balcony rail
- South wing addition in footprint polygon
