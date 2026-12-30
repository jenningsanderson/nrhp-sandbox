---
nrhp_ref: '82004303'
nrhp_refs_all:
- '82004303'
name: Ludwigs, George, House
state: washington
county: Walla Walla
county_slug: walla_walla
city: Walla Walla
address: 125 Newell St.
gers_id: 47922da0-3612-4791-9242-8a7dc7c62790
status: held
publishable: false
held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
lon: -118.3330759
lat: 46.0627841
eave_height_m: 7.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004303
quality:
  verdict: HELD
  score: 3.3
  mean: 3.3
  held_reason: 'Footprint fit 2.5: low-confidence match; ships held, quality noted.'
  iterations: 5
  rounds: 5
  confidence: low
  provisional: true
  footprint_mismatch: Low-confidence match; Bellcast hip simplified; River rock approximated
  gaps_count: 3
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
    largest fix: porch rail missing; added rail, dormer rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/walla_walla/index.yaml
model_file: models/washington/walla_walla/82004303/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 82004303 — Ludwigs, George, House

125 Newell St., Walla Walla, Walla Walla County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.30. GERS `47922da0-3612-4791-9242-8a7dc7c62790`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-118.3330759, 46.0627841); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Square frame house first story river rock, broad slightly bellcast hip roof hipped dormers tripartite Roman-arch windows, porch wood columns pedimented portico front steps, frieze/cornice consoles repeated roof/dormers; photo main facade wraparound porch, dormers, chimneys, stone wall.

Photo status: Photos p.1 viewed: SW main facade, porch, hip roof/dormers.

Footprint: Overture 2026-12-16.0, 22.1 x 13.9 m UV plan, fill 0.95, area 291 m2. Match confidence: low; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: porch rail missing; added rail, dormer rhythm unchanged.

Initial scores (stage 3): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.5, mean 3.30.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.5: low-confidence match; ships held, quality noted.

## Gaps / inferred / unseen

- Low-confidence match
- Bellcast hip simplified
- River rock approximated
