---
nrhp_ref: '87001334'
nrhp_refs_all:
- '87001334'
name: Seventh Street Theater
state: washington
county: Grays Harbor
county_slug: grays_harbor
city: Hoquiam
address: 313 Seventh St.
gers_id: 957a0910-dc8d-4f76-a19d-2e296a72b48d
status: finished
publishable: true
held_reason: null
lon: -123.8855682
lat: 46.9774887
eave_height_m: 12.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001334
quality:
  verdict: PASS
  score: 3.5
  mean: 3.5
  held_reason: null
  iterations: 5
  rounds: 5
  confidence: medium
  provisional: false
  footprint_mismatch: Flyloft/auditorium volume simplified; Tile/lead ornament simplified; Marquee lettering not
    fabricated
  gaps_count: 3
  judge_scores:
    massing: 3.5
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.5
  initial_scores:
    massing: 3.0
    openings: 3.5
    features: 3.5
    materials: 3.5
    footprint_fit: 3.5
    mean: 3.4
  review_status: same-agent critical second pass; independent review queued
  independent_review: false
  judge_summary: 'PASS; final massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50;
    largest fix: central bay pilasters missing; added pilasters, marquee/arch rhythm unchanged.'
sculpt: sculpt.py
index: models/washington/grays_harbor/index.yaml
model_file: models/washington/grays_harbor/87001334/candidate.gltf
package: Stage package is generated into the county zip archive; model binaries are not committed to git.
---

# 87001334 — Seventh Street Theater

313 Seventh St., Hoquiam, Grays Harbor County, Washington.

Status **finished**. Quality verdict **PASS**, final mean 3.50. GERS `957a0910-dc8d-4f76-a19d-2e296a72b48d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason.

`sculpt.py` is an individual standalone manual sculpt script. Running it with no arguments writes `candidate.gltf` beside the script. It embeds the Overture 2026-12-16.0 footprint ring in local metres about the footprint vertex-mean anchor (-123.8855682, 46.9774887); the NRHP locator point was not used for placement. Shared code is limited to sculpting primitives; massing, bay, roof, and feature decisions are explicit in this building's script. No generic generator model, photo texture, fabricated signage lettering, or statue was used.

## Evidence

Section 7: Theater steel/timber reinforced concrete pilings 1 to 3.5 stories, planar upper facade, shop/exit large glass storefronts, hip roof front gable half story clay tiles flyloft, central bay recesses columns balconies, corner one-story bay, arched marquee recessed entrance tile ticket booth, balcony door cartouche.

Photo status: Photos p.1 viewed: front facade SE, central gable/arch openings, marquee/storefront.

Footprint: Overture 2026-12-16.0, 48.3 x 30.5 m UV plan, fill 0.97, area 1431 m2. Match confidence: medium; provisional: False. Match evidence is preserved in the county index. Front orientation follows the script's explicit front edge / longest-edge frame; unseen elevations are inferred and listed below.

## Stages and judge fix

1. Footprint lock + massing.
2. Identity: openings, bays, porch/tower/features.
3. Materials + refinement; this candidate was judged.
4. Judge gate on the same geometry as stage 3; no stage-4 geometry.
5. Judge fix + re-judge: central bay pilasters missing; added pilasters, marquee/arch rhythm unchanged.

Initial scores (stage 3): massing 3.0, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.40.

Final scores (stage 5): massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint fit 3.5, mean 3.50.

Review status: same-agent critical second pass; independent review is queued and not claimed. See `JUDGE.md` for the regression/detail check.

## Gaps / inferred / unseen

- Flyloft/auditorium volume simplified
- Tile/lead ornament simplified
- Marquee lettering not fabricated
