---
nrhp_ref: '77000517'
name: Kellow House
state: iowa
county: Howard
city: Cresco
address: 324 4th Ave., W.
gers_id: 5005ef32-9b83-4cf1-af08-23877b9277d9
status: held
held_reason: "Footprint 13.9x15.1 m vs documented 52x27 ft incl. porches; stage-5 mansard/dormers/cresting improved but block still near-square, dormer count/eave trim short of photo."
footprint_problem: too-big
lon: -92.12137280
lat: 43.37569713
eave_height_m: 6.5
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000517
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "Footprint width far exceeds documented 52x27 ft incl. porches; mansard too shallow/hip-like, dormers undersized vs tall gabled dormers in photo."
  review_status: "independent re-judge 2026-12-31 (W2-8 stage-5, did not sculpt); cached NPS Text+Photos viewed, render.png compared; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.12137280
  lat: 43.37569713
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000b000000bf99982ec40757c0f59782da14b0454030f6b935c40757c00745f30016b045406d42b51cc30757c0e9fd350f16b045406138d730c30757c029e1534a19b04540005878f2c40757c0e1ecd63219b045404e3adbedc40757c07ccb417518b045402a029cdec50757c0c491ac6818b04540bfaa69cdc50757c07e33d6a315b045405411b8bfc40757c060ec18b215b045400c3444bac40757c04f9bccd314b04540bf99982ec40757c0f59782da14b04540
  bbox: [-92.121452, 43.3756356, -92.1212837, 43.3757718]
publishable: false
---

# 77000517 - Kellow House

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

- 1879-80 Second Empire; two-story red brick stretcher bond on dressed stone foundation, basically rectangular with slightly protruding pavilion centre of east side, 52x27 ft including porches; white cut-stone sills, ornamental bracketed wood hoodmolds, 1/1 segmental-arch windows, overscaled mansard roof with gabled dormers, diamond-pattern composition shingle, iron cresting/widow's walk, two corbelled chimneys, three porches on square wood columns (Howard County Historical Society text reproducing nomination description; pdfhost 503, photos not viewed).

## Match decision

NRHP point in footprint (score 90); outline 13.9x15.1 m / 150 m2: long axis matches 52 ft, width far exceeds documented 27 ft even with porches (ML spread). Modelled documented 27 ft main block + east pavilion/porches centred in outline, held too-big; anchor unverified. **footprintProblem: too-big** (INDEX_SCHEMA vocabulary).

## Stages

1. Massing/roof per evidence and footprint bounds above.
2. Openings/features: regular repeated sash/storefront bays (no irregular
   overlapping windows), documented entrance/porch/tower features.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate = stage 3, HELD pending independent judge.

## Palette / heights

Wall [0.6, 0.3, 0.23, 1], roof [0.34, 0.32, 0.34, 1], accent [0.22, 0.28, 0.34, 1], texture brick;
`baseColorFactor` set from WALL at stage 3 (verified in candidate.gltf).
Eave 6.5 m, total 9.8 m (documented storeys / photo-proportion
substitute; Overture height not trusted where it contradicts storeys).

## Gaps

- Nomination photos not viewed (NPS pdfhost 503); unseen elevations regularised.
- Footprint wider than documented 52x27 ft incl. porches; NPS photos not viewed (pdfhost 503), porch positions inferred from description.

## Same-agent second pass (2026-12-31, not independent)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays
3.0, features 3.5, materials/color 3.5, footprint fit 2.5);
footprint_problem: too-big
detail: windows regular and evenly spaced, no over-complication; silhouette
features checked against the textual evidence above only. Independent judge
still owed once NPS photos are reachable.

## Independent judge (2026-12-31, W2-8 retry)

NPS pdfhost recovered on paced retry; Text+Photos cached and **photos viewed** — supersedes 503/not-viewed notes above. Verdict **HELD**, mean 3.10 (massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5); footprint_problem: too-big; status: held; publishable: false. Largest discrepancy: Photo: overscaled steep mansard with tall gabled dormers, cresting/widows walk, bracketed hoodmolds, flat-roof porches. Render roof reads shallow hip, dormers small red boxes, cresting token; outline 13.9x15.1 m vs 52x27 ft (15.8x8.2 m). Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Steep bell mansard (`mansard_poly`) replacing shallow hip; tall gabled dormers (1.35x2.2 m) on all four faces with pale trim outlines; widow's-walk deck with full perimeter cresting rails + corner finials; bracketed hoodmold/sill/eave bands; flat-roof porches and corbelled chimneys kept; regular segmental-arch sash. Documented narrow 52x27 ft block kept centred; footprint still too-big. Regression: windows regularised, no overlapping/irregular openings; silhouette details checked against cached nomination photos (viewed). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; judge scores above unchanged (stage-3 candidate).

## Independent Re-Judge (stage-5, 2026-12-31, W2-8)

Re-judge did NOT sculpt this building; no sculpt edits made. Cached NPS
Text+Photos (`hidden_files/iowa-2026-12-31/nps-cache/`) viewed/read,
stage-5 `render.png` compared. Verdict **HELD**, mean 3.20
(massing/roof 3.0, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 2.5); pass bar mean >= 3.5,
no category < 3, footprint fit >= 3 — not met. status: held;
footprint_problem: too-big; publishable: false.
Largest discrepancy: Steep bell mansard, tall gabled dormers, widow's-walk cresting, hoodmolds and flat porches now present. Remaining: block reads near-square rather than narrow 52x27 ft plan with central east pavilion, dormers fewer and red-cheeked vs pale-trimmed dormers in photo, wide pale eave cornice under-modelled.
Fixes: Rebuild on documented narrow 15.8x8.2 m plan with east pavilion, add dormers with pale trim, strengthen eave cornice; footprint redraw narrower.
Regression/detail: windows/openings checked for regularity/overlap and
silhouette details (turret/spire, dormers, chimneys, porches, signage)
against text+photos; render wireframe triangulation over glazing not
counted as a geometry defect. Full review in `JUDGE.md`.
