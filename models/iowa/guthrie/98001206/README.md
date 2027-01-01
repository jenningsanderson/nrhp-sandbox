---
nrhp_ref: '98001206'
name: Cretsinger, John, House
state: iowa
county: Guthrie
city: Coon Rapids
address: 1363 Burl Ln.
gers_id: 0b864e90-37fa-4d77-affc-a8407901ddb8
status: held
held_reason: "Footprint ~2.7x documented cabin+lean-to area (149.5 m2 vs ~55 m2); stage-5 white weatherboard/saltbox/entry hood now read correctly but footprint fit fails gate."
footprint_problem: too-big
lon: -94.71453500
lat: 41.81275500
eave_height_m: 2.9
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001206
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_problem: too-big
  held_reason: "Footprint ~2.7x documented cabin+lean-to area; model brown exposed-log with oversized pale chimney vs white weatherboard photos, entry hood/dormers wrong."
  review_status: "independent re-judge 2026-12-31 (W2-8 stage-5, did not sculpt); cached NPS Text+Photos viewed, render.png compared; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.71453500
  lat: 41.81275500
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000036936fb6b9ad57c07e7214200ae8444040d9942bbcad57c07e7214200ae8444040d9942bbcad57c097361c9606e8444036936fb6b9ad57c097361c9606e8444036936fb6b9ad57c07e7214200ae84440
  bbox: [-94.71461, 41.812701, -94.71446, 41.812809]
publishable: false
---

# 98001206 - Cretsinger, John, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD**. NPS cache-first: no cached PDFs for this ref and
pdfhost returned 503 (paced attempts 2026-12-31, no 429); evidence below is
from NPS indexed nomination text/captions and labelled substitute summaries.
**Photos not viewed** — do not treat as photo-reviewed.

## Evidence

- 1853 log cabin by Benjamin and Joseph Tuttle; original 1.5-story house 19x23 ft (5.8x7.0 m), lean-to kitchen 8x22 ft (2.4x6.7 m) added after 1867; wood/log walls, stone foundation, asphalt roof (nomination form categories via NPS indexed text; NPS pdfhost 503 on 2026-12-31, photos not viewed).

## Match decision

NRHP point in footprint (score 90), but outline 12.4x11.9 m / 149.5 m2 is roughly double the documented cabin+lean-to plan (~55 m2); no candidate fits documented size. Kept GERS, modelled documented cabin mass centred on anchor inside outline, held too-big; anchor unverified. **footprintProblem: too-big** (INDEX_SCHEMA vocabulary).

## Stages

1. Massing/roof per evidence and footprint bounds above.
2. Openings/features: regular repeated sash/storefront bays (no irregular
   overlapping windows), documented entrance/porch/tower features.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.42, 0.3, 0.2, 1], roof [0.3, 0.28, 0.26, 1], accent [0.18, 0.22, 0.26, 1], texture wood;
`baseColorFactor` set from WALL at stage 3 (verified in candidate.gltf).
Eave 2.6 m, total 4.7 m (documented storeys / photo-proportion
substitute; Overture height not trusted where it contradicts storeys).

## Gaps

- Nomination photos not viewed (NPS pdfhost 503); unseen elevations regularised.
- Footprint far larger than documented 19x23 ft cabin + 8x22 ft lean-to; NPS photos not viewed (pdfhost 503), openings regularised.

## Same-agent second pass (2026-12-31, not independent)

Verdict **HELD**, mean 2.70 (massing/roof 3.0, openings/bays
2.5, features 3.0, materials/color 3.0, footprint fit 2.0);
footprint_problem: too-big
detail: windows regular and evenly spaced, no over-complication; silhouette
features checked against the textual evidence above only. Independent judge
still owed once NPS photos are reachable.

## Independent judge (2026-12-31, W2-8 retry)

NPS pdfhost recovered on paced retry; Text+Photos cached and **photos viewed** — supersedes 503/not-viewed notes above. Verdict **HELD**, mean 2.40 (massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 2.0, footprint fit 2.0); footprint_problem: too-big; status: held; publishable: false. Largest discrepancy: Photos (now viewed) show white weatherboard saltbox cabin+lean-to, small gabled entry hood and modest chimney; render is dark-brown log walls, giant pale chimney stack, and dormer-like cuts in lean-to roof. Footprint 149.5 m2 vs documented 19x23 ft + 8x22 ft (~55 m2). Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Repainted off-white weatherboard (WALL 0.88/0.86/0.80, `baseColorFactor` from WALL); true saltbox section — steep front slope, long rear slope over north lean-to, saltbox gable ends with paired small gable windows; small gabled entry hood on posts + steps; modest ridge chimney replacing giant pale stack; regular sash throughout, no lean-to dormers. Documented cabin mass kept centred; footprint still ~2.7x documented area (too-big). Regression: windows regularised, no overlapping/irregular openings; silhouette details checked against cached nomination photos (viewed). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; judge scores above unchanged (stage-3 candidate).

## Independent Re-Judge (stage-5, 2026-12-31, W2-8)

Re-judge did NOT sculpt this building; no sculpt edits made. Cached NPS
Text+Photos (`hidden_files/iowa-2026-12-31/nps-cache/`) viewed/read,
stage-5 `render.png` compared. Verdict **HELD**, mean 3.10
(massing/roof 3.5, openings/bays 3.0, features 3.5,
materials/color 3.5, footprint fit 2.0); pass bar mean >= 3.5,
no category < 3, footprint fit >= 3 — not met. status: held;
footprint_problem: too-big; publishable: false.
Largest discrepancy: Stage 5 fixed the prior faults: off-white weatherboard, saltbox section, small gabled entry hood on posts, modest ridge chimney, no lean-to dormers — matching photos. Remaining: footprint 149.5 m2 vs documented 19x23 ft + 8x22 ft lean-to (~55 m2), roof plane/overhang overscaled and lean-to elevation largely blank vs photo windows.
Fixes: Footprint redraw/rematch to documented cabin+lean-to; add lean-to windows, soften roof overhang/chimney cap. No further colour change.
Regression/detail: windows/openings checked for regularity/overlap and
silhouette details (turret/spire, dormers, chimneys, porches, signage)
against text+photos; render wireframe triangulation over glazing not
counted as a geometry defect. Full review in `JUDGE.md`.
