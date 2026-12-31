---
nrhp_ref: 100011803
name: Joseph and Joan Farrell Residence
state: hawaii
county: Honolulu
city: Honolulu
address: 3196 Diamond Head Road
gers_id: 7d6f3227-b660-4cb7-9337-92195110e936
status: held
held_reason: "not digitized; assumptive identity unverified; floor geometry approximate"
footprint_problem: unsure-match
lon: -157.81439443
lat: 21.25699002
eave_height_m: 14.5
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011803
  materials_status: not-digitized-substitute
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "not digitized; assumptive identity unverified; floor geometry approximate"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "not-digitized-substitute"
sculpt: sculpt.py
anchor:
  lon: -157.81439443
  lat: 21.25699002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000078c201e30fba63c0af850fdbcc4135401fd6c0fb0fba63c01eedc90dd0413540061e296c10ba63c0e34ae251cf4135404e71660510ba63c0a372b8fbc1413540dd2eea490fba63c013567435c34135405dd1f7640fba63c05395b6b8c6413540408dd6ac0eba63c046fb69edc741354058fdb6cc0eba63c0d3eb600ecc413540935a83520fba63c0035c902dcb413540f290ce650fba63c0089dc6accd41354078c201e30fba63c0af850fdbcc413540
  bbox: [-157.8145047, 21.2568662, -157.8142914, 21.2570809]
publishable: false
---

# 100011803 - Joseph and Joan Farrell Residence

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (judge fix round, = candidate, pending re-judge). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict PENDING-JUDGE.

## Evidence

NPS not digitized. Substitute: 1978-84 tropical brutalism, bare concrete, five massive concrete cylinders bedrock-to-top, cantilevered floors exploding outward, geometric rooms (triangle/circle/hexagon), upside-down plan public top, pool terrace added 1984 (nomination snippets + AHL). No photos viewed; floor shapes approximate.

## Match decision

Chosen 7d6f3227 nearest 12.4m (assumptive <=25m), irregular ML outline consistent with cantilevered geometric floors. REJECTED 664fb1f0 OSM plain 26.5x9.6m rectangle 18.4m east - form contradicts cantilevered description, likely neighbour. Identity unverified - no name/address tag on either.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.

## Palette / heights

Wall [0.54, 0.55, 0.54, 1], roof [0.43, 0.44, 0.43, 1], accent [0.1, 0.17, 0.22, 1], texture
concrete. Eave 14.5 m, total 16.8 m.

## Gaps

nomination not digitized; assumptive nearest, identity unverified; floor geometry approximate. Footprint problem: assumptive-nearest.

## Judge round (stage 3) and stage-5 fix

Independent judge: mean 2.60, HELD. Largest discrepancy: generic stacked
rectangular plates in cream stucco for a bare-concrete house of geometric
(triangle/circle/hexagon) cantilevered rooms on five massive cylinders;
footprint identity unverified. Full review in JUDGE.md (intact).

Stage 5 (pending independent re-judge; no new verdict/score set): rebuilt
floor plates as geometric polygons inside the footprint bounds (hexagon,
triangle-chamfered plate, 12-gon circular-room plate, hexagon, broad
octagonal top public floor) exploding in alternating directions, each on
an oversized cantilever slab; all five cylinders enlarged (r=1.45 m) and
run full-height bedrock-to-top with footing rings; palette changed to grey
bare concrete with dark glazing; glazing varied by floor (sparse small
openings below, broad dark bands on the top public floor), uniform X-muntin
rows and panelization removed; 1984 pool terrace rebuilt as a railed deck
with inset pool surface. FOOTPRINTS/GERS unchanged; identity still
unverified (assumptive nearest) — flagged, not rematched. Regression pass:
windows regular, silhouette now geometric vs substitute evidence, no added
complexity without evidence. Build verified `uv run python sculpt.py`
exit 0; render viewed; saved rounds/stage-5.gltf.
