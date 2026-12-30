---
nrhp_ref: '85003204'
nrhp_refs_all:
- '85003204'
name: Stella Blacksmith Shop
state: washington
county: Cowlitz
county_slug: cowlitz
city: Stella
address: 8530 Ocean Beach Hwy.
gers_id: 007cb6d2-54f6-465f-b225-ee7a037a6f78
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence/smaller footprint; ships held, quality noted.'
lon: -123.1217759
lat: 46.1904918
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003204
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence/smaller footprint; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match, footprint smaller than nomination dimensions; Forge interior not modelled
  gaps_count: 2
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
    largest fix: false-front sign band weak; added band (lettering not fabricated), shop rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/cowlitz/index.yaml
model_file: models/washington/cowlitz/85003204/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 85003204 — Stella Blacksmith Shop

8530 Ocean Beach Hwy., Stella, Cowlitz County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `007cb6d2-54f6-465f-b225-ee7a037a6f78`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.1217759, 46.1904918); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story wood frame blacksmith shop horizontal drop siding, rectangular 36x26 ft, gable roof false-front parapet east facade; photo: white board walls, dark windows, false front/sign, chimney. Matched footprint 52 m2 smaller than 36x26 ft, low-confidence.

Photo status: Photos p.1 viewed: toward southeast, false front, gable roof, board siding.

Footprint: Overture 2026-12-16.0, 8.3 x 6.3 m UV plan, fill 0.99, area 52 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: false-front sign band weak; added band (lettering not fabricated), shop rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence/smaller footprint; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match, footprint smaller than nomination dimensions
- Forge interior not modelled
