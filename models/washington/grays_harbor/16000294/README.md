---
nrhp_ref: '16000294'
nrhp_refs_all:
- '16000294'
name: Hotel Morck
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Aberdeen
address: 215 S. K St.
gers_id: d2baa7f0-04b2-4199-910c-250708e059b9
status: finished
publishable: true
held_reason: null
lon: -123.8189107
lat: 46.9728715
eave_height_m: 17.5
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000294
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: Photos not digitized; NW extension in footprint; Terra cotta simplified
  gaps_count: 3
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
    features: 3.0
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: bay pilasters missing; added pilasters, hotel grid unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/16000294/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 16000294 — Hotel Morck

215 S. K St., Aberdeen, Grays Harbor County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `d2baa7f0-04b2-4199-910c-250708e059b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8189107, 46.9728715); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Classical Revival hotel poured concrete frame rectangular + NW extension, brick/terra cotta asphalt roof, entry south wing roman brick; inferred multi-story hotel grid from footprint/height 14.3 m.

Photo status: Photos PDF not digitized; text-only label, S7 used.

Footprint: Overture 2026-12-16.0, 47.2 x 40.7 m UV plan, fill 0.78, area 1506 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, hotel grid unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Photos not digitized
- NW extension in footprint
- Terra cotta simplified
