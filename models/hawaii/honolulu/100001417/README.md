---
nrhp_ref: 100001417
name: Cooper Apartments
state: hawaii
county: Honolulu
city: Honolulu
address: 413 Seaside Ave.
gers_id: 00bea20d-a3e3-47ee-bb41-86a9a9e4a21b
status: held
held_reason: "quality below judge bar at stage 5; L footprint oversize vs floor area (lanai/courtyard included)"
footprint_problem: too-big
lon: -157.82658848571427
lat: 21.280461199999998
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001417.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001417.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001417
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "quality below judge bar at stage 5; L footprint oversize vs floor area (lanai/courtyard included)"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "digitized-text+embedded-photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.82658848571427
  lat: 21.280461199999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aaa8b00874ba63c04e85d3ddd0473540d6bf907a74ba63c02c5f3c28cd473540c5cd041e73ba63c00d65f217c4473540a872da5372ba63c0a49b0eaeca4735404ef9c6c672ba63c0089dc6accd47354024ed461f73ba63c0928c41ccca473540aaa8b00874ba63c04e85d3ddd0473540
  bbox: [-157.8267186, 21.2803359, -157.826456, 21.2805308]
publishable: false
---

# 100001417 - Cooper Apartments

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 2,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Materials status: Text PDF digitized with embedded photos 1-12 viewed; separate Photos PDF not digitized (placeholder PNG). Quality verdict HELD at stage 3 (prior mean 2.90); stage-5 fix pending independent re-judge.

## Evidence

Two-story L-shaped CMU apartment building, wings 24.5ft wide, longer perpendicular Seaside Ave, shorter parallel, enclosed NW courtyard with moongate (7.8ft dia), lanai/walkways overlooking courtyard both floors, hipped roof flat concrete tile, sliding windows, fireplace in courtyard mauka wall. Photos 1-12 viewed.

## Match decision

Named 7777b7be 'Cooper Apartments' (268m2 rectangle NE, 8.5m) REJECTED as misnamed neighbouring apartment block: rectangular, contradicts L-plan. Chosen 00bea20d (244m2, score36.1, 3.9m): outline is L-shaped with wings ~7.5m wide matching 24.5ft wings and courtyard notch; oversize vs 1746sqft/floor (162m2, lanai/courtyard included), flagged oversize.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.
4. Independent judge gate: HELD, mean 2.90 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Solid teal moongate disc and steep intersecting hips replace the open moongate-under-stairs courtyard and low tile roof; lanai glazing does not read. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Roofs lowered to a low-pitch hip (total 8.4 -> 7.45 m) in paler flat concrete tile with broad boxed eaves; moongate rebuilt as an open segmented ring with metal gate bars in a scalloped courtyard wall, straight-run stair over it to the second-floor lanai, dogleg stair with perforated screen at the short-wing end; courtyard lanai/walkways both floors on rectangular columns with railing; sliding-window sets of three three-pane units on courtyard and outer faces, X-muntin panels removed, teal accent replaced by green-grey frames. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Eave 6.0 m, total 8.4 m (evidence in sculpt.py/README above).
Wall [0.92, 0.9, 0.84, 1], roof [0.55, 0.38, 0.3, 1], accent [0.3, 0.42, 0.4, 1], texture cmu.

## Gaps

Footprint problem: oversize. L footprint oversize vs floor area; named neighbour rejected; stage-5 fix pending re-judge. Colours from photos/text as
noted; interior and non-modelled contributing/ancillary structures excluded
where stated in match decision.
