---
nrhp_ref: '91000643'
nrhp_refs_all:
- '91000643'
name: US Post Office--Colfax Main
state: washington
county: Whitman
county_slug: whitman
city: Colfax
address: S. 211 Main St.
gers_id: 96c3ce8e-7328-407d-9b67-e54b006a0072
status: held
publishable: false
held_reason: 'Footprint fit 2.5: matched name is a church, identity uncertain; ships held pending verification.'
lon: -117.3644934
lat: 46.8781023
eave_height_m: 6.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000643
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: matched name is a church, identity uncertain; ships held pending verification.'
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: 'Match name Plymouth Congregational Church: identity to verify; Garland panels simplified'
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
    largest fix: bay pilasters missing; added pilasters, Palladian rhythm unchanged. Match name church flagged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/91000643/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 91000643 — US Post Office--Colfax Main

S. 211 Main St., Colfax, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `96c3ce8e-7328-407d-9b67-e54b006a0072`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.3644934, 46.8781023); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: One-story red brick post office raised basement, terra cotta entablature/brick parapet, green tile hip roof behind parapet three pedimented dormers, terra cotta watertable, central entry/flanking Palladian/fan windows, garland panels, loading platform flat metal marquee steel posts.

Photo status: Photos p.1 viewed: brick post office hip roof dormers, arched entry/windows, platform left.

Footprint: Overture 2026-12-16.0, 24.3 x 14.4 m UV plan, fill 1.00, area 350 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: bay pilasters missing; added pilasters, Palladian rhythm unchanged. Match name church flagged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: matched name is a church, identity uncertain; ships held pending verification.

## Gaps / inferred / unseen

- Match name Plymouth Congregational Church: identity to verify
- Garland panels simplified
