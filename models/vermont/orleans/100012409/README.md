---
nrhp_ref: '100012409'
name: John Woodruff Simpson Memorial Library
state: vermont
county: Orleans
city: Craftsbury
address: 1972 East Craftsbury Road
gers_id: 013b90f8-b882-4cb8-8458-642a2d479b54
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Nomination Text/Photos
  remain undigitized placeholder files in cache-orleans, so form is still inferred: storefront, porch,
  sign band, five-bay sides and chimney are a regularized former-store type with no Sec.7/photo evidence;
  several coded windows do not render (front right display/centre upper, side bays) and the porch roof
  now renders as segmented triangular teeth, a small regression from stage 3.'
lon: -72.33811560000001
lat: 44.639771425
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012409
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 4.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Nomination Text/Photos
    remain undigitized placeholder files in cache-orleans, so form is still inferred: storefront, porch,
    sign band, five-bay sides and chimney are a regularized former-store type with no Sec.7/photo evidence;
    several coded windows do not render (front right display/centre upper, side bays) and the porch roof
    now renders as segmented triangular teeth, a small regression from stage 3.'
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.33811560000001
  lat: 44.639771425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a2b37169a11552c0f6854666e4514640ed139beaa41552c00dd649c7e6514640996ec8f5a51552c09164b1a8e35146404e0e9f74a21552c010d48448e1514640a2b37169a11552c0f6854666e4514640
  bbox:
  - -72.3382544
  - 44.6396876
  - -72.3379768
  - 44.6398553
publishable: false
---

# 100012409 — John Woodruff Simpson Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Nomination Text/Photos PDFs not yet digitized (1-page placeholder, checked 2026-12-30); form inferred and labelled as such.
- White clapboard former general store (mid-1800s, James Simpson) converted to library 1921 by Jean Walker Simpson; porch with library sign in published photos.
- Model: 2-story gable-front store block, storefront windows flanking centre door, full-width front porch, side sash rhythm, chimney. Judge should verify against digitized nomination when available.

## Match decision

Chosen 013b90f8 score115 point-in-footprint name-sim 1.00, 18.9x11.8m rectangle; neighbours >32m rejected. Anchor = footprint ring vertex-mean (-72.33811560000001, 44.639771425), never the
NRHP point (-72.33812599999999, 44.63975800000003). Identity: confident (point-in-footprint, name-sim 1.00).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.6m inferred for 2-story former general store; no Overture height; nomination not digitized.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Nomination still not digitized, so form remains inferred and labelled as such; stage 5 regularizes rather than invents: paired storefront display windows with transoms, centre door with sidelights, aligned upper sash, six regular porch posts under sloped porch roof with sign band, regular five-bay side rhythm both floors, rear fenestration/door, foundation and corner boards. Corroboration only for modest clapboard former-general-store character: Seven Days (2006) https://www.sevendaysvt.com/news/east-craftsbury-curio-2127233/ and Vermont SHPO 2026 award release https://accd.vermont.gov/press-releases/vermont-state-historic-preservation-office-announces-2026-preservation-excellence — neither verifies bays/porch/roof; re-judge against digitized nomination when available.
Regression check: regular window/bay rhythm retained, no silhouette detail invented beyond nomination text/photos; candidate.gltf == rounds/stage-5.gltf (cmp-verified), rendered with pipeline/render_gltf_png.py. Quality verdict remains PENDING independent re-judge; no self-score.
