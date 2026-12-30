---
nrhp_ref: '04000200'
nrhp_refs_all:
- '04000200'
name: Cordova Theater
state: washington
county: Whitman
county_slug: whitman
city: Pullman
address: 135 N. Grand Ave.
gers_id: db357e6f-9218-47d0-a2e0-b172da66fd8e
status: held
publishable: false
held_reason: 'Footprint fit 2.0: footprint strip cannot represent L theater; ships held pending rematch.'
lon: -117.1818487
lat: 46.7302621
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000200
quality:
  verdict: HELD
  score: 3.0
  mean: 3.0
  held_reason: 'Footprint fit 2.0: footprint strip cannot represent L theater; ships held pending rematch.'
  iterations: 5
  rounds: 5
  confidence: high
  provisional: true
  footprint_mismatch: Footprint narrow strip vs L theater/auditorium; Medallions/banner simplified
  gaps_count: 2
  judge_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  initial_scores:
    massing: 2.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 2.0
    mean: 3.0
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'HELD; final massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00;
    largest fix: marquee sign band emphasis added; lettering not fabricated, facade rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/whitman/index.yaml
model_file: models/washington/whitman/04000200/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 04000200 — Cordova Theater

135 N. Grand Ave., Pullman, Whitman County, Washington.

Status **held**. Quality verdict **HELD**, final mean 3.00. GERS `db357e6f-9218-47d0-a2e0-b172da66fd8e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-117.1818487, 46.7302621); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Spanish Colonial/Art Deco theater L footprint, two-story brick/stucco flat tar roof, massive marquee projecting 10 ft covering round-arched clerestory, ceramic tile bulkhead, name banner/medallions bas-relief, wrought iron/glass doors, auditorium 53x88 ft. Footprint narrow 214 m2 strip, not full L.

Photo status: Photos p.1 viewed: facade marquee/sign, storefront doors, adjacent tall block.

Footprint: Overture 2026-12-16.0, 35.8 x 6.1 m UV plan, fill 0.98, area 214 m2. Match confidence: high; provisional: True. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: marquee sign band emphasis added; lettering not fabricated, facade rhythm unchanged.

Initial scores (stage 3): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00.

Final scores (stage 5): massing 2.5, openings 3.5, features 3.5, materials 3.5, footprint fit 2.0, mean 3.00.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

Held reason: Footprint fit 2.0: footprint strip cannot represent L theater; ships held pending rematch.

## Gaps / inferred / unseen

- Footprint narrow strip vs L theater/auditorium
- Medallions/banner simplified
