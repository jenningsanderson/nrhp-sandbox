---
nrhp_ref: '81000229'
name: Clay County Courthouse
state: iowa
county: Clay
city: Spencer
address: W. 4th St. and 3rd Ave., W.
gers_id: 6cca81c9-e2e8-4a80-bf25-839764bffe36
status: held
held_reason: "Independent stage-5 re-judge HELD below bar (mean 3.40): dome/belfry and corner domes fixed, but corner domes oversize globes and basement openings fragmented."
footprint_problem: none
lon: -95.14826115
lat: 43.14178632
eave_height_m: 11.0
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000229
quality:
  verdict: HELD
  score: 3.40
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "Independent stage-5 re-judge HELD below bar (mean 3.40): dome/belfry and corner domes fixed, but corner domes oversize globes and basement openings fragmented."
  review_status: "independent stage-5 re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.14826115
  lat: 43.14178632
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000d90b60257ac957c08b55dee929924540189ef24380c957c0a9407793299245405f364b1380c957c060ef59322292454021a4b8f479c957c0ad44ea8722924540d90b60257ac957c08b55dee929924540
  bbox: [-95.14846801757812, 43.14166259765625, -95.14805603027344, 43.141910552978516]
publishable: false
---

# 81000229 - Clay County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held** - stage-5 fix held pending independent re-judge; prior independent judge redo 2026-12-31 Iowa W3-1, mean 3.00, HELD (see JUDGE.md).

## Evidence

Iowa Site Inventory (Section 7 equivalent): 1901, sandstone walls, neoclassical, clock tower and giant portico impressive features; continuation: red stone, pillars capped with terra cotta, domes capped with bronze. Photos: south giant pedimented portico, square clock tower with colonnaded belfry and dome+finial, corner pavilions with small domes, raised basement + two tall floors, stone banding.

## Match decision

Assigned 6cca81c9 kept: point-in-footprint, 761.4 m2, 31x26 m, matches courthouse block; no reassignment. footprint_problem none. Anchor = footprint ring vertex-mean (-95.14826115, 43.14178632), unverified;
never the NRHP locator point. **footprint_problem: none** (single
INDEX_SCHEMA vocabulary value).

## Stages

1. Massing/roof on footprint scale per evidence above.
2. Openings/features: regular windows/doors only, no irregular overlap.
3. Materials/refinement: bands/trim/chimney/dormers as evidenced; candidate.
4. Judge gate: HELD (see JUDGE.md).
5. Stage-5 fix (2026-12-31, held pending independent re-judge): colonnaded belfry (eight columns, dark core, entablature) carrying a true light-coloured dome replacing pyramidal cap; corner pavilions now true bronze-grey domes; windows regularised as solid panels; chimney in wall stone not near-black accent. Footprint none unchanged.

## Palette / heights

Wall [0.62, 0.36, 0.28, 1], roof [0.3, 0.32, 0.34, 1], accent [0.18, 0.22, 0.26, 1], texture stone
(baseColorFactor written). Eave 11.0 m, total 24.0 m.

## Gaps

North elevation not photographed; windows regularised. Dome profile faceted.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held. Candidate verified identical to `rounds/stage-5.gltf` by SHA-256; `render.png` newer than candidate/stage-5 (fresh, stage-5 labelled), no rebuild needed. Evidence: README + NPS cache text/photos (cache-first, never Overpass). Scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 3.5; mean 3.40. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: none. publishable: false.

Render vs inventory/photos: red sandstone neoclassical block, giant pedimented south portico, raised basement, regular tall windows, colonnaded belfry with light dome+finial replacing pyramid, and domed corner pavilions all read; footprint fits. Deductions: corner domes are oversize dark spheres perched on pavilions vs small bronze domes in photo; basement window band fragmented/pale; clock/belfry detail small. No over-complication regression. Next fix: shrink/flatten corner domes, regularise basement openings.
