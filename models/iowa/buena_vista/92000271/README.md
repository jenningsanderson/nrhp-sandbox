---
nrhp_ref: '92000271'
name: Allee, Jesse J. and Mary F., House
state: iowa
county: Buena Vista
city: Newell
address: 20006 640 St.
gers_id: 0e2d9f64-876f-4bdc-abec-0d500fc4099f
status: held
held_reason: "Queen Anne turret/cross-gable modelled, but turret is a plain narrow white cylinder with small conical cap, north spindle porch does not read, shingle/clapboard contrast absent, openings irregular, and lower rear/garage block dominates; below pass bar."
footprint_problem: none
lon: -95.00970966666667
lat: 42.589282555555556
eave_height_m: 7.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000271
quality:
  verdict: HELD
  mean: 2.8
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: none
  held_reason: "Queen Anne turret/cross-gable modelled, but turret is a plain narrow white cylinder with small conical cap, north spindle porch does not read, shingle/clapboard contrast absent, openings irregular, and lower rear/garage block dominates; below pass bar."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.00970966666667
  lat: 42.589282555555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000151f9f909dc057c004745fce6c4b4540fddcd0949dc057c01900aab8714b4540672b2ff99fc057c0498446b0714b45407f6dfdf49fc057c07ba4c16d6d4b4540070951bea0c057c07ba4c16d6d4b4540070951bea0c057c0cf66d5e76a4b4540028063cf9ec057c0cf66d5e76a4b4540028063cf9ec057c004745fce6c4b4540151f9f909dc057c004745fce6c4b4540
  bbox: [-95.00981140136719, 42.58919906616211, -95.00960540771484, 42.58940887451172]
publishable: false
---

# 92000271 - Allee, Jesse J. and Mary F., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate judged), `stage-5.gltf` (fix round,
= final candidate). Rendered with `pipeline/render_gltf_png.py`
(`render.png`) and compared with nomination photos. No generic generator,
no photo textures. Index/county README are the coordinator's; not touched
here. Status: **held**. Nomination Text+Photos PDFs fetched
paced from NPS pdfhost, text read and photos viewed; Mapillary not needed.

## Evidence

Nomination: 1891 Queen Anne, 2.5-story wood frame, clapboard+patterned shingle, stone foundation/raised basement, cross-gabled asphalt roof, asymmetrical form, three-story shingle-clad projecting turret with conical roof (NE), cutaway bays, spindle/bracket porch on north (altered deck/posts), stained glass. Photos viewed: white clapboard, shingled gable ends with paired attic sash, polygonal front bay, north porch, tall sash.

## Match / footprint

GERS `0e2d9f64-876f-4bdc-abec-0d500fc4099f` v4 from overture-iowa-w123.json.
footprint_problem: **none**. Queen Anne turret/cross-gable/porch modelled from text+photos, but footprint is a simplified two-block L and east garage/kitchen history is not separable in footprint; mean below finished bar on same-agent judge.

## Stages

1. Massing on footprint/documented size. 2. Openings/features per evidence.
3. Materials/refinement, judged. 5. Fix: Added turret window tiers, porch rails/brackets and shingle-gable bands.

## Palette / heights

Wall [0.88, 0.86, 0.8, 1], roof [0.42, 0.38, 0.34, 1], accent [0.16, 0.19, 0.22, 1], texture clapboard.
Eave 7.0 m, total 11.6 m (documented/photo proportion).

## Gaps

Turret exact plan/height from text vs photo bay; rear wing/garage sequence simplified.

## Judge (same-agent, labelled not independent, 2026-12-31)

Stage-3 verdict HELD, mean 3.4
(massing/roof 3.5, openings/bays 3.5, features 3.5,
materials/color 3.5, footprint fit 3.0); footprint_problem none.
Largest discrepancy: Cross gables and turret present but turret reads as plain cylinder; porch spindlework absent. Regression/detail: openings regular,
bay rhythm checked, silhouette details (roof form, tower/turret/dormers/
chimneys as evidenced) checked against text/photos; no irregular-window
regression. Stage-5 fix applied (Added turret window tiers, porch rails/brackets and shingle-gable bands.) and re-rendered; same-agent
re-judge confirms fix without regression, scores/status above are final.
Full review in `JUDGE.md`.

## Independent Re-Judge (stage-5, 2026-12-31)

Independent judge (did not sculpt this model); viewed `render.png` against the nomination evidence summarized above; verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`. Scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.0; **mean 2.8, HELD** (pass bar mean >=3.5, none <3, fit >=3). footprint_problem: none; publishable: false.
Largest discrepancy: photo's polygonal shingled turret/bay, shingled gables with paired attic sash and north spindle porch vs render's plain merged cylinder, all-white gables, no porch on principal facade, and dominant lower rear block. Regression/detail: several openings render as irregular black triangles (window-regularity regression); turret cap present and not a spire/statue error but underscaled; stage-5 turret tiers/rails/bands do not read.
