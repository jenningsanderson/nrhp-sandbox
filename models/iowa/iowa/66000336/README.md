---
nrhp_ref: '66000336'
name: Upper South Hotel
state: iowa
county: Iowa
city: Middle Amana
address: NE Iowa County
gers_id: d1fcc9dd-d316-41ba-8cf9-154983c50f32
status: held
held_reason: "District nomination (Amana Colonies) gives no building-specific description of Upper South Hotel; model uses district vernacular (large rectangular gable-roofed brick, white trim, plain sash) on the matched footprint, so openings/features/material are inferred, not evidenced for this building."
footprint_problem: none
lon: -91.9682042
lat: 41.76562993333333
eave_height_m: 8.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000336
quality:
  verdict: HELD
  mean: 2.9
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 2.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: none
  held_reason: "District nomination (Amana Colonies) gives no building-specific description of Upper South Hotel; model uses district vernacular (large rectangular gable-roofed brick, white trim, plain sash) on the matched footprint, so openings/features/material are inferred, not evidenced for this building."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.9682042
  lat: 41.76562993333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000b29bbe43f6fd56c02a519bddffe144407008556af6fd56c053d048dfffe14440cff98447f6fd56c06828493206e24440dab2d716f9fd56c03ed7ad5406e2444045381c4cf9fd56c014ed2aa4fce14440bd74eed1f6fd56c0913c2185fce1444022991fc9f6fd56c0a273c817fee14440e136644df6fd56c09036e911fee14440b29bbe43f6fd56c02a519bddffe14440
  bbox: [-91.96835327148438, 41.76551818847656, -91.96815490722656, 41.76581954956055]
publishable: false
---

# 66000336 - Upper South Hotel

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

Nomination is Amana Colonies district: older structures large, at least two stories, sturdy rectangular gable-roofed brick/brownish sandstone/clapboard, little decoration except wooden door hoods/porches, brick hoodmoulds/sills, white wooden trim. Photos are district views, none identified as this hotel. Footprint 464 m2, long N-S block with east notch.

## Match / footprint

GERS `d1fcc9dd-d316-41ba-8cf9-154983c50f32` v4 from overture-iowa-w123.json.
footprint_problem: **none**. District nomination (Amana Colonies) gives no building-specific description of Upper South Hotel; model uses district vernacular (large rectangular gable-roofed brick, white trim, plain sash) on the matched footprint, so openings/features/material are inferred, not evidenced for this building.

## Stages

1. Massing on footprint/documented size. 2. Openings/features per evidence.
3. Materials/refinement, judged. 5. Fix: Regularised bay rhythm to footprint length, added plain door hood and twin chimneys typical of district description; kept inference labelled held.

## Palette / heights

Wall [0.58, 0.36, 0.27, 1], roof [0.36, 0.33, 0.3, 1], accent [0.88, 0.86, 0.8, 1], texture brick.
Eave 8.6 m, total 12.2 m (documented/photo proportion).

## Gaps

No building-specific text/photo: storeys, material, porch, bay rhythm all inferred from district vernacular + footprint.

## Judge (same-agent, labelled not independent, 2026-12-31)

Stage-3 verdict HELD, mean 2.9
(massing/roof 3.0, openings/bays 3.0, features 2.5,
materials/color 3.0, footprint fit 3.0); footprint_problem none.
Largest discrepancy: Plausible Amana block but generic; no evidenced hotel features, porch/bays conjectural. Regression/detail: openings regular,
bay rhythm checked, silhouette details (roof form, tower/turret/dormers/
chimneys as evidenced) checked against text/photos; no irregular-window
regression. Stage-5 fix applied (Regularised bay rhythm to footprint length, added plain door hood and twin chimneys typical of district description; kept inference labelled held.) and re-rendered; same-agent
re-judge confirms fix without regression, scores/status above are final.
Full review in `JUDGE.md`.

## Independent Re-Judge (stage-5, 2026-12-31)

Independent judge (did not sculpt this model); viewed `render.png` against the nomination evidence summarized above; verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`. Scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.0; **mean 2.9, HELD** (pass bar mean >=3.5, none <3, fit >=3). footprint_problem: none; publishable: false.
Largest discrepancy: plausible long Amana brick block with regular sash, door hood and twin chimneys, but generic — storeys, brick material, porch/door hood, bay rhythm and notched-wing roof are inferred from district vernacular, with no hotel-specific feature evidenced. Regression/detail: openings regular, no ornament beyond district door hood/chimneys, plain gable silhouette as district text describes; no detail misreading.
