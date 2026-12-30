---
nrhp_ref: '82004204'
nrhp_refs_all:
- '82004204'
name: Vancouver Public Library
state: washington
county: Clark
county_slug: clark
city: Vancouver
address: 1511 Main St.
gers_id: 4e9ec95c-bfa3-42e7-8661-26a7957bcf27
status: finished
publishable: true
held_reason: null
lon: -122.671203
lat: 45.6331084
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004204
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: high
  provisional: false
  footprint_mismatch: S7 sparse; form photo-led; Cast concrete ornament simplified; Overture height 15.9 m rejected
    vs photo scale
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
    largest fix: entrance parapet/sign band weak; added band above entry, arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/clark/index.yaml
model_file: models/washington/clark/82004204/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 82004204 — Vancouver Public Library

1511 Main St., Vancouver, Clark County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `4e9ec95c-bfa3-42e7-8661-26a7957bcf27`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-122.6712030, 45.6331084); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Carnegie library rectangular brick, concrete foundation, metal eaves, cast concrete details, large parapet above main entrance; photo small: one-story brick block, hip/pyramid roof, chimney, arched windows, entrance bay.

Photo status: Photos p.1 viewed: SE view, brick library, pyramid/hip roof, chimney.

Footprint: Overture 2026-12-16.0, 23.5 x 21.5 m UV plan, fill 0.80, area 404 m2. Match confidence: high; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: entrance parapet/sign band weak; added band above entry, arch rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- S7 sparse; form photo-led
- Cast concrete ornament simplified
- Overture height 15.9 m rejected vs photo scale
