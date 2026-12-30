---
nrhp_ref: 02000087
nrhp_refs_all:
- 02000087
name: Stanwood IOOF Public Hall
state: washington
county: Snohomish
county_slug: snohomish
city: Stanwood
address: 27128 102nd Ave. NW
gers_id: 0e4756e9-ac15-4d1d-acfc-79d5ebeb2ff0
status: held
publishable: false
held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
  held with quality noted.'
lon: -122.3709544
lat: 48.2430131
eave_height_m: 10.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000087
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships
    held with quality noted.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Footprint fill 0.71, long hall vs narrow street front redistributed; Interior balcony not
    modelled
  gaps_count: 2
  judge_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.3
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.0
    materials: 3.5
    footprint_fit: 3.0
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30;
    largest fix: hall sign/frieze band weak; added band below parapet, window rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/02000087/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 02000087 — Stanwood IOOF Public Hall

27128 102nd Ave. NW, Stanwood, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `0e4756e9-ac15-4d1d-acfc-79d5ebeb2ff0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.3709544, 48.2430131); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Vernacular wood hall rectangular 35x87 ft, ~40 ft high, concrete foundation, originally gable roof hipped at rear, balcony inside; photo shows tall narrow false-front-like street facade with paired windows and weathered wood siding.

Photo status: Photos p.1 viewed: narrow tall wood front, two window levels, parapet/gable behind.

Footprint: Overture 2026-12-16.0, 32.5 x 20.8 m UV plan, fill 0.71, area 480 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: hall sign/frieze band weak; added band below parapet, window rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint fit 3.0, mean 3.20.

Final scores (stage 5): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.0, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Below judge pass bar: final mean 3.30 (bar mean >= 3.5, no category < 3, footprint fit >= 3); ships held with quality noted.

## Gaps / inferred / unseen

- Footprint fill 0.71, long hall vs narrow street front redistributed
- Interior balcony not modelled
