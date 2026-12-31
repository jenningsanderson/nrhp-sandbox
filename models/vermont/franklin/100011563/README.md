---
nrhp_ref: '100011563'
name: H.H. Mower General Store
state: vermont
county: Franklin
city: Sheldon
address: 200 Bridge Street
gers_id: af2d4bf0-6b78-4684-86d3-5296235b27e2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: yellow
  clapboard, restored storefront with display windows and board-facade sign band, regular second-story
  hall windows. Remaining: windows irregular X openings, store/post-office/hall distinction still weak,
  chimney yellow. Substitute text only. No regression.'
lon: -72.942330225
lat: 44.881545450000004
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011563
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: yellow
    clapboard, restored storefront with display windows and board-facade sign band, regular second-story
    hall windows. Remaining: windows irregular X openings, store/post-office/hall distinction still weak,
    chimney yellow. Substitute text only. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: none material for rectangle; storefront rhythm inferred from substitute description
materials_note: 'Substitute: Sheldon Historical Society/Messenger/Preservation Trust summaries.'
sculpt: sculpt.py
anchor:
  lon: -72.942330225
  lat: 44.881545450000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000061133e004e3c52c0cd8d8e50d870464066998fb5503c52c021787c7bd7704640dd706946503c52c03a22dfa5d4704640a34a83914d3c52c0e637f17ad570464061133e004e3c52c0cd8d8e50d8704640
  bbox:
  - -72.9424261
  - 44.8814895
  - -72.9422344
  - 44.8816014
publishable: false
---

# 100011563 — H.H. Mower General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.60); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- Substitute sources: rebuilt early 1930s after 1932 fire; general store + post office first floor, open hall second, town clerk basement.
- Now Sheldon Historical Society Museum; footprint named Sheldon Historical Society, rectangle 13.4x9.8m.
- Messenger describes yellow building and restored storefront under later board facade; NPS Text/Photos placeholders.

## Match decision

confident: point-in named Sheldon Historical Society footprint. Chosen af2d4bf0-6b78-4684-86d3-5296235b27e2 score 90.0, dist 0.0m,
area 131.4m2, Overture height None, name 'Sheldon Historical Society',
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.942330225, 44.881545450000004), never the NRHP point [-72.94232999999997, 44.88155000000006].
Footprint problem: none material for rectangle; storefront rhythm inferred from substitute description.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.2m two-story store/hall; Overture height null.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Yellow store/hall renders beige; restored storefront under the board facade is one sparse opening beside the door, second-story hall windows are irregular X openings with blank faces, and no store/post-office/hall distinction reads. Substitute text only.

Fix applied: yellow clapboard, restored storefront with two display windows and board-facade sign band, regular second-story hall windows, store/post-office entries. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
