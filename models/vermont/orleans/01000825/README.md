---
nrhp_ref: 01000825
name: District Number Four School
state: vermont
county: Orleans
city: Craftsbury
address: 116 N. Craftsbury Rd.
gers_id: 8e2a5448-e7d4-433b-aafc-a04dc57c30f8
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Oversize ML footprint
  still caps the verdict: model is rooted at documented 7.2 m width inside a 17.3x10.3 m rectangle. Stage
  5 also removes the documented 1947 north door and substitutes three irregular north windows (Sec.7:
  north door, one remaining 6/6, basement lights), the south-left sash does not render, and the belfry
  lacks finial/brackets with a solid dark bell box.'
lon: -72.3747143
lat: 44.6375191
eave_height_m: 4.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000825.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000825.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000825
quality:
  verdict: HELD
  score: 3.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Oversize ML footprint
    still caps the verdict: model is rooted at documented 7.2 m width inside a 17.3x10.3 m rectangle.
    Stage 5 also removes the documented 1947 north door and substitutes three irregular north windows
    (Sec.7: north door, one remaining 6/6, basement lights), the south-left sash does not render, and
    the belfry lacks finial/brackets with a solid dark bell box.'
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 2.5
footprint_problem: 'oversize: 17.3x10.3m ML rectangle exceeds documented two-room plan (rooms c.27x23.5ft
  and 21x15ft); model rooted inside footprint at documented scale'
sculpt: sculpt.py
anchor:
  lon: -72.3747143
  lat: 44.6375191
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000095f4ebffa1752c0dfddca129d5146403d52335afd1752c09a99999999514640f08c11e4fb1752c06b35da6097514640bc992c49f91752c0b1790bda9a514640095f4ebffa1752c0dfddca129d514640
  bbox:
  - -72.3748384
  - 44.6374322
  - -72.3745902
  - 44.637606
publishable: false
---

# 01000825 — District Number Four School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- 1.5-story Greek Revival clapboard two-room schoolhouse, gable roof, centre chimney, concrete foundation, open belfry with bell on west end, hipped belfry roof.
- Paneled corner pilasters, full entablature on eaves facades, cornice returns, triangular louvered fan and Standard sign in west gable.
- c.1927 banks of four large 12/12 sash in both gable ends; centre south entrance with four-panel door, sidelights and later porch. Photos 2-3 show belfry, window banks, south porch.

## Match decision

Chosen 8e2a5448 score41.2 name-sim 1.00 dist23.8m; all other candidates >237m away. Anchor = footprint ring vertex-mean (-72.3747143, 44.6375191), never the
NRHP point (-72.37489092099997, 44.63775846500005). Identity: confident (name-sim 1.00, 23.8m).
Footprint problem: oversize: 17.3x10.3m ML rectangle exceeds documented two-room plan (rooms c.27x23.5ft and 21x15ft); model rooted inside footprint at documented scale.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.6m, belfry to 10.0m from 1.5-story schoolhouse photos; Overture height 11.4m is belfry-scale, not eave.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Width reduced 9.2 m to documented 7.2 m (23.5 ft classroom; ~15 m length kept), ridge 6.95 m; belfry cap reduced to 1.64 m hipped pyramid with bell; round disc replaced by triangular louvered fan + Standard sign band; south porch pedimented (entablature, gable roof, sidelights); invented north door removed (windows + basement lights); east gable sash added.
Regression check: regular window/bay rhythm retained, no silhouette detail invented beyond nomination text/photos; candidate.gltf == rounds/stage-5.gltf (cmp-verified), rendered with pipeline/render_gltf_png.py. Quality verdict remains PENDING independent re-judge; no self-score.
