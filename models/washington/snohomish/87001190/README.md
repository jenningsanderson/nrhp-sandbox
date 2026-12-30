---
nrhp_ref: '87001190'
nrhp_refs_all:
- '87001190'
name: Three Fingers Lookout
state: washington
county: Snohomish
county_slug: snohomish
city: Darrington
address: Darrington Ranger District on the southernmost peak
gers_id: f2d6dc64-2e6e-4f57-8723-8587ca48b6fb
status: finished
publishable: true
held_reason: null
lon: -121.6878399
lat: 48.1699069
eave_height_m: 2.8
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001190
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Rock/catwalk not modelled; Photo distant; detail S7-led
  gaps_count: 2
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
    largest fix: ridge cap/finial missing; added finial, fenestration unchanged.'
sculpt: sculpt.py
index: models/washington/snohomish/index.yaml
model_file: models/washington/snohomish/87001190/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 87001190 — Three Fingers Lookout

Darrington Ranger District on the southernmost peak, Darrington, Snohomish County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `f2d6dc64-2e6e-4f57-8723-8587ca48b6fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-121.6878399, 48.1699069); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story single-room 14x14 ft wood-frame L-4 Grange Hall lookout, simple gable roof cedar shingles with wood cap, wraparound windows, on southernmost peak.

Photo status: Photos p.1 viewed: distant cab on rock peak, east/north elevations; form from S7.

Footprint: Overture 2026-12-16.0, 5.4 x 4.1 m UV plan, fill 0.93, area 21 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: ridge cap/finial missing; added finial, fenestration unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Rock/catwalk not modelled
- Photo distant; detail S7-led
