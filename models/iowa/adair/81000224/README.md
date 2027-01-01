---
nrhp_ref: '81000224'
name: Adair County Courthouse
state: iowa
county: Adair
city: Greenfield
address: Iowa Ave. and 1st St.
gers_id: c1d1a6a7-7cf9-427f-9675-c9037f038302
status: held
held_reason: "Cross-gables, stone gablets and arched entrance/stairs replace the low hip and invented turrets, but the roof is now a chaotic overlap of main/cross/corner gables, pavilions protrude beyond the straightened 35.6x25.8 m rectangle, the east face reads largely blank in the render, and the central raised mass vs 'tower removed, no date' text remains unresolved."
footprint_problem: too-big
lon: -94.46017653
lat: 41.3048731
eave_height_m: 10.5
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000224
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Cross-gables, stone gablets and arched entrance/stairs replace the low hip and invented turrets, but the roof is now a chaotic overlap of main/cross/corner gables, pavilions protrude beyond the straightened 35.6x25.8 m rectangle, the east face reads largely blank in the render, and the central raised mass vs 'tower removed, no date' text remains unresolved."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.46017653
  lat: 41.3048731
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000005e9ac706779d57c0485f52c609a744405262d7f6769d57c0949ff94102a7444044577d09709d57c0d58e876302a744401aefd819709d57c08a4ee0e709a744405e9ac706779d57c0485f52c609a74440
  bbox: [-94.4604034, 41.3047564, -94.4599609, 41.3049965]
publishable: false
---

# 81000224 - Adair County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD (independent judge 2026-12-31)**.

## Evidence

Inventory: 1891-92, S.E. Maxon architect, brick, Victorian Romanesque, tower removed (no date), almost identical to Monona County Courthouse. Photo viewed: raised basement + two tall floors, steep hipped/cross-gabled roof, projecting central pavilion with gable, arched paired windows, stone banding/trim, corner masses.

## Match decision

Index match retained (6.3 m): 35.6x25.8 m rectangle covers courthouse square block but straightens pavilions; modelled pavilions within/against outline. **footprintProblem: too-big** (vocab per
`models/INDEX_SCHEMA.md`); sculptor footprint-fit estimate 2.5/5.
Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py`).
2. Openings/features per evidence above.
3. Materials/refinement: bands/trim, palette wall [0.52, 0.3, 0.22, 1], roof
   [0.3, 0.26, 0.24, 1], accent [0.2, 0.24, 0.28, 1], texture brick. Eave 10.5 m,
   total 14.2 m. Candidate = stage 3, HELD.

## Gaps

Only one small photo; rear/side pavilions regularised, roof cross-gable geometry approximated.

## Independent judge (2026-12-31, did not sculpt)

Evidence/gaps: Inventory Text+Photos digitized in cache; single small courthouse photo viewed (enlarged). Text is inventory-only, no Section 7 description - gap labelled. Verdict **HELD**, mean 2.80 (massing/roof 2.5, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 2.5); footprint_problem: too-big; status: held; publishable: false. Largest discrepancy: A vast low hip roof over the full 35.6x25.8 m rectangle with invented corner pyramid turrets; the photo shows steep cross-gabled pavilions with light stone gablets, a central raised tower mass (text says tower removed, no date - discrepancy retained), and a prominent arched entrance with stairs. Pavilions protrude beyond the straightened rectangle. Fixes: Rebuild roof as steep cross-gables over pavilioned masses inside a corrected footprint, delete corner turrets, model light gablets and the arched entrance/stairs, and resolve tower-removed text vs central mass in photo before modelling it. Regression/detail: Window bays regular but too uniform/tall; silhouette regression is the invented corner turrets and flattened hip. Stone banding present, basement band too tall/bright. Full review in `JUDGE.md`. No sculpt edits made by judge; index/county README are the coordinator's.

## Stage 5 (2026-12-31, fix per independent JUDGE.md; held pending re-judge)

Vast low hip roof and invented corner pyramid turrets deleted; roof rebuilt as steep main gable with cross-gables over S/N and W/E central pavilions and corner pavilion masses, light stone gablets on S/N pavilion and corner faces, prominent arched entrance with wider stairs, basement band lowered, window heights reduced, undocumented dormers removed. Central raised mass kept low and unspired: photo shows a central mass, inventory text says tower removed (no date) — discrepancy retained, not resolved by inventing a tower. Total height now 16.2 m. Footprint rectangle still straightens pavilions (too-big). `rounds/stage-5.gltf` saved, `candidate.gltf` = stage 5, `render.png` re-rendered, no-arg `sculpt.py` verified. Status remains **held** pending independent re-judge; scores above are the stage-3 judge scores.
