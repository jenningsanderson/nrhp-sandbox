---
nrhp_ref: '06000730'
nrhp_refs_all:
- '06000730'
name: Trafton School
state: washington
county: Snohomish
county_slug: snohomish
city: Arlington
address: 12616 Jim Creek Rd.
gers_id: 4e4c1f65-48a1-402e-927c-1711c79e99a9
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.0596174
lat: 48.2366634
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000730.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000730.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000730
quality:
  verdict: HELD
  score: 3.4
  mean: 3.4
  held_reason: 'Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: true
  footprint_mismatch: Photos not digitized; Bellcast cupola simplified to pyramid cap; Rear wing in footprint polygon
  gaps_count: 3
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
    largest fix: portico steps emphasis weak; widened steps, classroom rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/06000730/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 06000730 — Trafton School

12616 Jim Creek Rd., Arlington, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.40. GERS `4e4c1f65-48a1-402e-927c-1711c79e99a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.0596174, 48.2366634); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Classical Revival two-story weatherboard school rectangular 64x40 ft, concrete foundation, hip roof exposed rafter tails, classical entrance portico, square cupola with copper bellcast hip roof, one-story rear wing.

Photo status: Photos PDF is NPS not-digitized placeholder; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 21.6 x 18.0 m UV plan, fill 0.88, area 344 m2. Match confidence: medium; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: portico steps emphasis weak; widened steps, classroom rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.40 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Photos not digitized
- Bellcast cupola simplified to pyramid cap
- Rear wing in footprint polygon
