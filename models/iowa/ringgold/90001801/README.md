---
nrhp_ref: '90001801'
name: Middlefork Methodist Episcopal Church
state: iowa
county: Ringgold
city: Redding
address: S of US 169 on E side of Middle Fork, Grand R.
gers_id: 8841e704-52f8-414f-b50a-a074641a8d8f
status: held
held_reason: "independent stage-5 re-judge mean 3.50 at bar but footprint fit 2.5 <3 (too-big); see JUDGE.md"
footprint_problem: too-big
lon: -94.31753625
lat: 40.59650815
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001801
quality:
  verdict: HELD
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 4.0, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "independent stage-5 re-judge mean 3.50 at bar but footprint fit 2.5 <3 (too-big); see JUDGE.md"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31 Iowa W2-1; see JUDGE.md"
  publishable: false
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.31753625
  lat: 40.59650815
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000071e5ec9d519457c0e24a87985c4c44408e999f76539457c095511b8b5c4c444040a03369539457c044c18c29584c444024ec8090519457c091baf836584c444071e5ec9d519457c0e24a87985c4c4440
  bbox: [-94.3175942, 40.5964405, -94.3174783, 40.5965758]
publishable: false
---

# 90001801 - Middlefork Methodist Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/text. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held after independent stage-5 re-judge**.
Nomination Text+Photos PDFs fetched cache-first sequentially paced from NPS
pdfhost (no 429) and read/viewed as noted below.

## Evidence (nomination Section 7 / inventory description read; photos viewed unless labelled)

- 1886 single-storey white clapboard Italianate rural church, rectangular 26x44 ft on limestone foundation; facade blank save double entrance with gothic transom and rounded hood mold, concrete stoop; each side four evenly spaced tall thin round-hooded 4-over-4 windows (rearmost closer to rear), rear wall absolutely blank, corner boards with capitals, frieze board, eaves moldings, grey asphalt roof, brick chimney centred on plan, no steeple/tower. Photos viewed.

## Match decision

Top candidate 8841e704 accepted on name 'Middle Fork Church' (name-sim 0.62) and isolation, but 141.6 m2 / 9.8x15.0 m vs nomination 26x44 ft (106 m2): outline oversize in both axes; model built to nomination dimensions inside outline. Anchor unverified. **footprint_problem: too-big**.

## Stages

1. Massing: footprint-rooted volumes and roof form from nomination/photos.
2. Openings/features: regular rectangular window/door openings in evidenced bays (no fan-triangulated window polys), entrances and identity features.
3. Materials/refinement: wall material with baseColorFactor, trim/bands/cornice/foundation, candidate = stage 5, held pending independent re-judge.

## Palette / heights

Eave 4.6 m, total 7.4 m. Wall [0.9, 0.88, 0.83, 1], roof [0.42, 0.42, 0.44, 1].

## Gaps

- pending-judge; name-matched footprint is too-big vs 26x44 ft nomination, model sized to nomination; anchor unverified
- Silhouette checked against nomination/photos: no invented statue/spire; any tower/sign/chimney modelled only where evidenced above.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Systemic stage-5 fix: regular rectangular windows emitted as single quads (not centroid fan-triangles), sculptor centre set to plan centre so outward offsets point out, openings/bands proud of 1.2 m wall panels, dark accent glazing with trim only as frame border; materials keep explicit baseColorFactor. Regression: bay rhythm/heights otherwise unchanged, no invented statue/spire/signage. Four evenly spaced tall regular side windows per side (rearmost closer to rear) with round hood-mold caps/crowns, gothic transom over double door, corner-board capitals, frieze/eaves molding, blank facade/rear, stoop, centred chimney, no steeple. Footprint too-big vs 26x44 ft retained, anchor unverified. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged (stage-3 judge, see JUDGE.md).

## Re-Judge — stage 5 (independent, 2026-12-31)

HELD, mean 3.50 (massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 4.0, footprint fit 2.5); footprint_problem: too-big; publishable: false. Largest discrepancy: Footprint oversize in both axes (fp gate fails despite mean at bar). Secondarily round hood-molds read as small fans and gothic transom reads as plain square light over double door. Full review in JUDGE.md (Re-Judge section). Index/county README sync is coordinator's.
