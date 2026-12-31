---
nrhp_ref: '86003220'
name: Hulett Farm
state: vermont
county: Rutland
city: Wallingford
address: US 7
gers_id: 1eb7bf30-c808-4e34-bb96-541d57e19fc2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Saltbox rear slope,
  sidelighted central entrance and regular 5-bay sash fix stage-3 features with no regression, but the
  farmhouse remains an oversize 19.4x12.5 m rectangle on an assumptive-nearest footprint; the secondary
  segment is a partition/lower-roof overlay and 12/8 sash is only a muntin strip.
lon: -72.99019319375
lat: 43.433782075
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003220
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Saltbox rear slope,
    sidelighted central entrance and regular 5-bay sash fix stage-3 features with no regression, but the
    farmhouse remains an oversize 19.4x12.5 m rectangle on an assumptive-nearest footprint; the secondary
    segment is a partition/lower-roof overlay and 12/8 sash is only a muntin strip.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: assumptive nearest (17.8m); farm outbuildings/barn separate, not modelled
sculpt: sculpt.py
anchor:
  lon: -72.99019319375
  lat: 43.433782075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000400000011000000eec4f6a45d3f52c03fc6dcb584b74540839bd6b75d3f52c0aaa4a9f985b74540ca8f53cf5d3f52c0915ca38a87b7454094efbecf5d3f52c0791ad58e87b745405f9445065e3f52c0fc9ccc8987b7454076a565a45e3f52c0afa3607c87b74540ab6dd454603f52c01ab6775787b745406f0d6c95603f52c09d386f5287b745401c6b35da603f52c08bfb8f4c87b745408dc4baa7613f52c05644f23a87b745405d120c8c613f52c08cd3b59b85b7454034c7a821603f52c0097fd0c485b74540d5a76620603f52c0e6c292bc84b745404002356b5f3f52c039efffe384b74540a60f5d505f3f52c01633c2db83b745406b2bf6975d3f52c069311ddf83b74540eec4f6a45d3f52c03fc6dcb584b74540040000009a50d20d5e3f52c09ee2827d85b74540a643a7e75d3f52c0f1e0dd8085b74540a643a7e75d3f52c033a2597e85b745409a50d20d5e3f52c09ee2827d85b7454004000000b866e1a15e3f52c0a44396bb85b74540a03b1cb85e3f52c0eb7992cf86b74540e70187ab5e3f52c0a9b816d286b74540b866e1a15e3f52c0a44396bb85b74540050000000663e9e85d3f52c0d365d6f786b745403b037ee85d3f52c0d9b27c5d86b74540e2ff33ef5d3f52c056e8cdf286b74540ee4e2d115e3f52c002ea72ef86b745400663e9e85d3f52c0d365d6f786b74540
  bbox:
  - -72.9903354
  - 43.4337115
  - -72.9900875
  - 43.4338244
publishable: false
---

# 86003220 — Hulett Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Hulett Farm house c.1810: vernacular Federal wood-frame clapboard 2.5 stories, marble slab foundation, slate gable roof parallel to highway, saltbox rear extension, two interior chimneys, symmetrical 5-bay east facade, sidelighted central entrance, 12/8 upper sash, south porch.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 1eb7bf30 score 22.2, dist 17.8m, area 173m2; evidence ['dist 17.8m']. Rejected neighbours: 002ed43c (0, 128m), 1c303060 (0, 94m). Anchor = footprint ring vertex-mean (-72.99019319375, 43.433782075), never
the NRHP point ([-72.99055304099994, 43.433788897000056]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest (17.8m); farm outbuildings/barn separate, not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 3°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.8), (3.9, 5.5)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 6.0 m, roof ridge 9.2 m, overall 9.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.9/5**
(massing_roof 3.0, openings_bays 3.0,
features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: assumptive-nearest (score 22.2, 17.8m, weak; flagged).
Footprint problem: assumptive nearest (17.8m); farm outbuildings/barn separate, not modelled.
Largest discrepancy: Oversize 19.4x12.5 m rectangle for the 2.5-story farmhouse with no saltbox rear slope, no sidelighted central entrance surround and generic window rhythm instead of symmetrical 5-bay east facade with 12/8 upper sash; identity itself is assumptive-nearest at 17.8 m.

Stage-5 changes, addressing that discrepancy first: Saltbox rear slope built as a long shed roof down the rear elevation; sidelighted central entrance surround (pilasters, entablature, narrow sidelights) on the symmetrical five-bay front with regular narrower sash and a horizontal muntin strip marking the 12/8 upper sash; partition strips and a lower side-segment roof so the oversize merged outline reads as house plus secondary segment, marble slab foundation in trim.
Generic fenestration regression also fixed where present: documented
front/side bay counts restored (they were swapped on E/W fronts), a single
centre door instead of twin generic doors on even-bay fronts, and regular
narrower sash. Clean final `sculpt.py` (no stage parameter, no superseded
geometry); `candidate.gltf` == `rounds/stage-5.gltf`, package rebuilt with
`build-sculpting-package`. Regression/detail pass vs stage 3: rendered
stage-5 candidate compared with the stage-3 render and nomination
text/photos; overlay roofs that produced a jumbled silhouette were removed
where they appeared, no unevidenced signature detail added, regular
window/bay rhythm retained. **Verdict pending independent re-judge;
stage-3 scores above kept, no new score claimed, status remains held.**
Full judge record in `JUDGE.md`.
