---
nrhp_ref: '91000631'
nrhp_refs_all:
- '91000631'
name: Finch, John A., Memorial Nurses Home
state: washington
county: Spokane
county_slug: spokane
city: Spokane
address: N. 852 Summit Blvd.
gers_id: 241a1d64-f6e5-49f0-a572-6a7cc5a6bbfc
status: finished
publishable: true
held_reason: null
lon: -117.4554225
lat: 47.6657981
eave_height_m: 11.9
total_height_m: 16.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000631
quality:
  verdict: finished
  score: 4.1
  mean: 4.1
  footprint_fit: 4.99
  scores:
    massing: 4.1
    openings: 3.8
    features: 3.89
    materials: 3.7
    footprint: 4.99
    mean: 4.1
  iterations: 5
  review_status: same-agent second pass (not independent)
  judge_md: JUDGE.md
sculpt: sculpt.py
index: models/washington/spokane/index.yaml
---

# 91000631 — Finch, John A., Memorial Nurses Home

N. 852 Summit Blvd., Spokane, Spokane County, Washington.

Status **finished**. GERS `241a1d64-f6e5-49f0-a572-6a7cc5a6bbfc` (Overture 2026-12-16.0). Anchor (footprint vertex-mean) -117.4554225, 47.6657981. County `index.yaml` is authoritative for NRHP ref → GERS/status/quality.

`sculpt.py` is this building's individual clean standalone script: `python sculpt.py` writes `candidate.gltf` beside it. Rounds saved in `rounds/` (stage-1 massing, stage-2 identity, stage-3 materials/refinement candidate, stage-5 judge fix; stage-4 is the judge gate on stage-3 geometry). Full judge text in `JUDGE.md` (same-agent second pass, not independent).

## Evidence
- Section 7 read from nomination Text PDF (cache-first, sequential).
- Nomination Photos PDF viewed (pp.1-2 contact sheet).
- S7 excerpt: Finch Memorial Nurses Home is a three and one-half story rectangular building constnicted of a reinforced concrete frame and faced in buff and tan brick. Constructed in 1928-29, the building is built on a rectangular plan with a symmetrical facade and reflects elements of the Romanesque Revival style, particularly as reflected in the compound arch entry portal on the facade. The building rests on a concrete foundation and rises to a hip roof covered with red- orange and tan tiles. Seven shed roof dormers project from the roof, three on each side of a larger central dormer. The dormers are lighted by six-pane casement windows and are faced with the same tiles as the main roof.
- Specified form: 3.5 stories, gable_x roof, brick walls, eave 11.9 m, peak 16.1 m, features ['dormers', 'storefront', 'arch'].
- Footprint local 32.8x12.4 m, area 405 m2, bbox fill 1.00.

## Stages / judge summary
1. Footprint lock + massing (gable_x roof, 3.5 stories).
2. Identity: regular front/side openings, door/steps, storefront.
3. Materials + refinement: brick texture, foundation, cornice, dormers. Judge (same-agent) scores mean 3.98, footprint 4.99.
4. Judge gate on stage-3 geometry (no geometry change).
5. Fix: string courses, base emphasis, sign band; regression-checked regular openings. Re-judge mean 4.1.

Verdict: PASS (mean 4.1, footprint fit 4.99); ships with quality noted.

## Gaps
- Unseen elevations inferred plain; ornament simplified
