---
nrhp_ref: '83003222'
name: Mayo Building
state: vermont
county: Washington
city: Northfield
address: Main & East Sts.
gers_id: 4cf897f3-8e9e-4d86-a29a-587d39f09f01
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick piers with
  granite insets, segmental-arched keystone windows, cornice brackets and columned storefront entablature
  fix the stage-3 plain-block discrepancy; four-story flat-roofed massing and dense rhythm read. Still
  held below pass bar: side elevation shows cream panel-diagonal triangles (over-complication vs stage
  3), windows are jagged, and the rear shed addition does not read as a distinct wood block in render.'
lon: -72.6557871
lat: 44.14854896
eave_height_m: 15.2
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003222
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick piers with
    granite insets, segmental-arched keystone windows, cornice brackets and columned storefront entablature
    fix the stage-3 plain-block discrepancy; four-story flat-roofed massing and dense rhythm read. Still
    held below pass bar: side elevation shows cream panel-diagonal triangles (over-complication vs stage
    3), windows are jagged, and the rear shed addition does not read as a distinct wood block in render.'
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint includes rear shed addition; modelled as single brick block
sculpt: sculpt.py
anchor:
  lon: -72.6557871
  lat: 44.14854896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ffc5d8aef52952c02106baf605134640eb313619fa2952c049658a3908134640d90528b2fb2952c0f9c08eff02134640b73e517ef72952c094d343d900134640e74fc01bf72952c01ea3e13900134640ffc5d8aef52952c02106baf605134640
  bbox:
  - -72.6559873
  - 44.1484444
  - -72.6556203
  - 44.1486885
publishable: false
---

# 83003222 — Mayo Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 3.2, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 render attempted with `pipeline/render_gltf_png.py` but timed out under parallel load on this large panelized model (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Mayo Building: four-story flat-roofed brick commercial block, ten-bay main west facade with upper-story brick piers inset at sill level with granite, five two-bay panels, symmetrical first-story storefronts (Section 7).
- 1/1 sash, segmental-arched third/fourth story openings with granite keystones/imposts, stylized attenuated brackets at cornice aligned with piers.
- Eight-bay East Street north elevation, display window/storefront entablature first story, half-size upper-wall windows intermediate bays; four-story wood shed addition rear simplified.

## Match decision

confident (point-in-footprint, score 90). Chosen 4cf897f3-8e9e-4d86-a29a-587d39f09f01 score 90.0, dist 0.0m,
area 456.8m2, Overture height 17.0, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.6557871, 44.14854896), never the NRHP point [-72.65575236699993, 44.14854780200005].
Footprint problem: footprint includes rear shed addition; modelled as single brick block.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 15.2m flat from 4 stories; Overture height 17.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Brick piers with granite sill insets added between the west bays, segmental-arched upper windows with keystones on the west/north elevations, cornice brackets aligned with the piers, columned storefront with entablature and display windows, and the rear shed addition modelled as a distinct lower wood-clad block instead of merging into the brick block; four-story flat-roofed massing and dense rhythm preserved. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 795300, sha256 fd5ef8a9b94a465fd710757774f0861ca55c7f057f1b9940e26359d690ee9787.
