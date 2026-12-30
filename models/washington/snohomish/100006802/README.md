---
nrhp_ref: '100006802'
nrhp_refs_all:
- '100006802'
name: Longfellow Elementary School
state: washington
county: Snohomish
county_slug: snohomish
city: Everett
address: 3715 Oakes Ave.
gers_id: 52dcbeed-65d3-4956-bccb-64b9d6c4ce72
status: held
publishable: false
held_reason: No digitized nomination text/photos and low-confidence complex footprint; ships held as inferred massing
  only, rematch + source review queued.
lon: -122.2037982
lat: 47.9675954
eave_height_m: 7.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006802
quality:
  verdict: HELD
  score: 2.4
  mean: 2.4
  held_reason: No digitized nomination text/photos and low-confidence complex footprint; ships held as inferred
    massing only, rematch + source review queued.
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Text/photos not digitized; Low-confidence match; identity/footprint unverified against nomination;
    All facade detail inferred from school typology, not evidence
  gaps_count: 3
  judge_scores:
    massing: 2.5
    openings: 2.5
    features: 2.5
    materials: 2.5
    footprint_fit: 2.0
    mean: 2.4
  initial_scores:
    massing: 2.5
    openings: 2.5
    features: 2.0
    materials: 2.5
    footprint_fit: 2.0
    mean: 2.3
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 2.0, mean 2.40;
    largest fix: entrance emphasis missing; added widened steps, bay rhythm unchanged. Still below bar.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/100006802/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 100006802 — Longfellow Elementary School

3715 Oakes Ave., Everett, Snohomish County, Washington.

Status **held**. Quality verdict **HELD**, final mean 2.40. GERS `52dcbeed-65d3-4956-bccb-64b9d6c4ce72`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.2037982, 47.9675954); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Nomination Text/Photos not digitized in NPS cache fetch; no S7 evidence available. Matched footprint is a large complex school outline (fill 0.53, low-confidence match, NRHP point 53.9 m away). Model is footprint massing + generic school bay rhythm only, explicitly inferred.

Photo status: Not digitized; not photo-reviewed. Substitute: footprint + name/address only.

Footprint: Overture 2026-12-16.0, 67.5 x 37.4 m UV plan, fill 0.53, area 1346 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance emphasis missing; added widened steps, bay rhythm unchanged. Still below bar.

Initial scores (stage 3): massing 2.5, openings 2.5, features 2.0, materials 2.5, footprint fit 2.0, mean 2.30.

Final scores (stage 5): massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint fit 2.0, mean 2.40.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: No digitized nomination text/photos and low-confidence complex footprint; ships held as inferred massing only, rematch + source review queued.

## Gaps / inferred / unseen

- Text/photos not digitized
- Low-confidence match; identity/footprint unverified against nomination
- All facade detail inferred from school typology, not evidence
