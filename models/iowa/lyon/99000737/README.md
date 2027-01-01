---
nrhp_ref: '99000737'
name: Reynolds, Charles B., Round Barn
state: iowa
county: Lyon
city: Doon
address: 2382 Harrison Ave.
gers_id: e371871d-dd95-4685-b21f-d5de946def5a
status: held
held_reason: "Independent stage-5 re-judge HELD: demolished (razed Sep 2009), no round footprint; historic model only, recommend leaveOffMap. Two-pitch gambrel/cupola improved but roof still broad disc-like."
footprint_problem: demolished
lon: -96.15623025
lat: 43.302999
eave_height_m: 6.1
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000737
quality:
  verdict: HELD
  score: 2.80
  mean: 2.80
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 1.0}
  footprint_fit: 1.0
  footprint_problem: demolished
  held_reason: "Independent stage-5 re-judge HELD: demolished (razed Sep 2009), no round footprint; historic model only, recommend leaveOffMap. Two-pitch gambrel/cupola improved but roof still broad disc-like."
  review_status: "independent stage-5 re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.15623025
  lat: 43.302999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000099b85510030a58c06f2c280ccaa64540c93cf207030a58c0ff209221c7a64540209be447fc0958c0118c834bc7a64540d8d47954fc0958c081971936caa6454099b85510030a58c06f2c280ccaa64540
  bbox: [-96.15644073486328, 43.30295181274414, -96.15602111816406, 43.30304718017578]
publishable: false
leave_off_map: "razed 2009; historic model only"
---

# 99000737 - Reynolds, Charles B., Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held** - stage-5 fix held pending independent re-judge; prior independent judge redo 2026-12-31 Iowa W3-1, mean 2.60, HELD (see JUDGE.md).

## Evidence

Section 7: two-storey true-round barn, 70 ft (21.3 m) diameter, stone foundation, sidewalls 20 ft (6.1 m) curved horizontal wood siding; 1924 two-pitch gambrel roof replacing conical roof, smaller cupola. Photos: white siding, small square windows, large sliding door, hay door, octagonal louvered cupola. Web: razed September 2009.

## Match decision

Assigned e371871d (328 m2, 33.5x10.4 m rectangle NW of NRHP point) rejected as the barn itself: no round/21 m footprint exists near the point in overture-iowa-w123 (607005ec 22x11.4 m SE, 3a1c26b3 13x8.2 m NE also rectangular sheds). Consistent with demolition. Model centred on assigned footprint vertex-mean anchor for want of a barn footprint; footprint_problem demolished, leave_off_map set. Coordinator: record demolished/no-model or keep historic-only off map. Anchor = footprint ring vertex-mean (-96.15623025, 43.302999), unverified;
never the NRHP locator point. **footprint_problem: demolished** (single
INDEX_SCHEMA vocabulary value).

## Stages

1. Massing/roof on footprint scale per evidence above.
2. Openings/features: regular windows/doors only, no irregular overlap.
3. Materials/refinement: bands/trim/chimney/dormers as evidenced; candidate.
4. Judge gate: HELD (see JUDGE.md).
5. Stage-5 fix (2026-12-31, held pending independent re-judge): historic-only steepening per judge - gambrel rebuilt as two true frustum pitches (steep lower, shallow upper, ~wall-height rise to cupola) replacing apex-cone disc roof; cupola shrunk (r1.65 to 1.25) with smaller louvres/cornice; hay door now distinct panel above sliding door; openings rebuilt as solid regular panels. Demolished/leave-off-map unchanged.

## Palette / heights

Wall [0.92, 0.9, 0.84, 1], roof [0.42, 0.38, 0.34, 1], accent [0.2, 0.24, 0.28, 1], texture clapboard
(baseColorFactor written). Eave 6.1 m, total 13.4 m.

## Gaps

Exact barn centre unverified (demolished); door azimuth from photos regularised to south.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held. Candidate verified identical to `rounds/stage-5.gltf` by SHA-256; `render.png` newer than candidate/stage-5 (fresh, stage-5 labelled), no rebuild needed. Evidence: README + NPS cache text/photos (cache-first, never Overpass). Scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 1.0; mean 2.80. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: demolished. publishable: false.

Render: true-round white drum, small square windows, sliding+hay doors and smaller louvered cupola now read; two gambrel pitches visible but roof remains very broad/flat-disc in silhouette vs nomination photo. Regression check: openings regular, no over-complication. Footprint gate is dispositive: assigned rectangle is a neighbouring shed, barn razed 2009, so fit 1.0 regardless of historic form. Recommend leaveOffMap / demolished record; do not publish on map.
