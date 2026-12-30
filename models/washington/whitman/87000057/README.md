---
nrhp_ref: '87000057'
nrhp_refs_all:
- '87000057'
name: Masonic Hall
state: washington
county: Whitman
county_slug: whitman
city: Farmington
address: Corner of Main and Second Sts.
gers_id: 5aa7daba-fc0a-4b3b-989b-cefa4b75b9a9
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -117.0454778
lat: 47.0902456
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000057
quality:
  verdict: HELD
  score: 3.2
  mean: 3.2
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match, footprint long vs hall; Mansard porch roof simplified flat; Outhouse
    separate
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  initial_scores:
    massing: 3.5
    openings: 3.0
    features: 3.5
    materials: 3.5
    footprint_fit: 2.5
    mean: 3.2
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20;
    largest fix: porch rail missing; added rail, five-bay rhythm redistributed on long footprint unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/87000057/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 87000057 — Masonic Hall

Corner of Main and Second Sts., Farmington, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.20. GERS `5aa7daba-fc0a-4b3b-989b-cefa4b75b9a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.0454778, 47.0902456); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Masonic Hall two-story rectangular gable roof pedimented bracketed cornice, five front window bays, four rear, two side, broad one-story front porch mansard shingle roof bracketed cornice Tuscan pillars/Ionic columns sheltering entry, outhouse separate.

Photo status: Photos p.1 viewed: looking NW, wood hall gable, porch left, tall windows.

Footprint: Overture 2026-12-16.0, 26.7 x 12.6 m UV plan, fill 0.98, area 329 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, five-bay rhythm redistributed on long footprint unchanged.

Initial scores (stage 3): massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Final scores (stage 5): massing 3.5, openings 3.0, features 3.5, materials 3.5, footprint fit 2.5, mean 3.20.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match, footprint long vs hall
- Mansard porch roof simplified flat
- Outhouse separate
