---
nrhp_ref: 00000831
name: House at 68 Highland Avenue
state: vermont
county: Orleans
city: Newport
address: 68 Highland Ave.
gers_id: 1d17c4a1-5020-4c84-b920-2322073ea138
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Recessed east porch
  is now flush, but its screens are solid near-black bands above the apron, reading as dark glass rather
  than the screened porch with half-height posts in photos 1/3 and hiding the porch-back sash/doors; south
  facade carries three full bays on all four stories although Sec.7 shows only the upper three stories
  there with the right bay being the porch front, and west/north rhythms are regularized beyond the evidence.
lon: -72.221303175
lat: 44.932621675
eave_height_m: 12.2
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000831
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Recessed east
    porch is now flush, but its screens are solid near-black bands above the apron, reading as dark glass
    rather than the screened porch with half-height posts in photos 1/3 and hiding the porch-back sash/doors;
    south facade carries three full bays on all four stories although Sec.7 shows only the upper three
    stories there with the right bay being the porch front, and west/north rhythms are regularized beyond
    the evidence.
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.221303175
  lat: 44.932621675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000babc395c2b0e52c0bd0c10165f774640205d6c5a290e52c0116dc7d45d7746404b83914d280e52c07bfda435617746401a83f34e2a0e52c092dd167662774640babc395c2b0e52c0bd0c10165f774640
  bbox:
  - -72.2213965
  - 44.932551
  - -72.2212099
  - 44.9326923
publishable: false
---

# 00000831 — House at 68 Highland Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- c.1919 four-story 3x3-bay rectangular wood-frame flat-roofed apartment building, poured concrete foundation, pressed-metal siding imitating rusticated stone.
- Recessed four-story porch on east facade, 6/1 sash, wide cottage windows with leaded transoms in centre bay, bracketed roof cornice, parapet on south/west/north, brick chimney east roof.
- Photos: south facade 3 bays x 3 visible stories, east facade stacked screened porches.

## Match decision

Chosen 1d17c4a1 score57.7 name-sim 1.00 dist7.3m, 12.5x10.6m rectangle = 3x3-bay block; neighbours rejected by name/distance. Anchor = footprint ring vertex-mean (-72.221303175, 44.932621675), never the
NRHP point (-72.22119131799997, 44.93272044100007). Identity: confident (name-sim 1.00, 7.3m).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 12.2m from documented four stories; Overture height 4.86m rejected as ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

East porch stack pulled flush inside the footprint as a recessed screened porch (apron, three screen bays per level, columns) with inset porch-back wall carrying paired sash + paneled door per level; flat-roof slab reduced to shallow overhang; top-floor sash lowered clear of cornice; west facade three sash per floor; flush east bays fenestrated.
Regression check: regular window/bay rhythm retained, no silhouette detail invented beyond nomination text/photos; candidate.gltf == rounds/stage-5.gltf (cmp-verified), rendered with pipeline/render_gltf_png.py. Quality verdict remains PENDING independent re-judge; no self-score.
