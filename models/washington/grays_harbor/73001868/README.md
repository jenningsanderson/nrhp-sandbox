---
nrhp_ref: '73001868'
nrhp_refs_all:
- '73001868'
name: Hoquiam's Castle
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 515 Chenault Ave.
gers_id: a5da8860-8d4c-4362-96e3-13ae1acb5470
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -123.8908187
lat: 46.9839916
eave_height_m: 10.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001868
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: Footprint fill 0.66; Stone arches/carved crests simplified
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
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40;
    largest fix: tower windows missing; added tower windows, porch/gable rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/73001868/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 73001868 — Hoquiam's Castle

515 Chenault Ave., Hoquiam, Grays Harbor County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `a5da8860-8d4c-4362-96e3-13ae1acb5470`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8908187, 46.9839916); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Castle mansion stone arches front/east porch turned wood pillars, oak doors carved crests beveled glass, observation tower/cupola circular 10 ft, bay windows, redwood shingles/siding; photo north exterior conical turret, gables/dormers, wraparound porch/bays.

Photo status: Photos p.1 viewed: north exterior, turret, porch, gables.

Footprint: Overture 2026-12-16.0, 20.4 x 28.4 m UV plan, fill 0.66, area 384 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: tower windows missing; added tower windows, porch/gable rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint fill 0.66
- Stone arches/carved crests simplified
