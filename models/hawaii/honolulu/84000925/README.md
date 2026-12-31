---
nrhp_ref: "84000925"
name: Battery Hasebrouck
state: hawaii
county: Honolulu
city: Honolulu
address: Ft. Kamehameha
gers_id: 667760dd-96c0-44d2-baaf-1fb129f45602
status: held
held_reason: "independent re-judge HELD mean 2.80; firing discs black/fan-like vs flat concrete circles; footprint too-big (6031 m2 battery+berm)"
footprint_problem: too-big
lon: -157.96122287222224
lat: 21.325082138888888
eave_height_m: 2.2
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000925
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 2.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "independent re-judge HELD mean 2.80; firing discs black/fan-like vs flat concrete circles; footprint too-big (6031 m2 battery+berm)"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.96122287222224
  lat: 21.325082138888888
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 01030000000100000013000000c01ce2c4bcbe63c087d569ee32533540254113bcbcbe63c0db2d6e4848533540b642a21ac0be63c058079b9548533540eef0321ec0be63c0c56460d339533540ed2f16e1c1be63c08f7fb09d39533540de0033dfc1be63c040f3debd48533540bd186fd0c3be63c0a55c2beb485335402e5e87c5c3be63c0ddc0d31a395335403682435ec5be63c0609fef5d39533540a4d06861c5be63c010cb660e495335408b5a50cec6be63c03a4a141049533540acc612d6c6be63c0918b2084365335405c7a8f8ec6be63c08fd25bf22e5335400363d8bcc5be63c00f0c207c28533540331bbf4bc4be63c04c169c66265335405f8fd321c1be63c0a5057987255335404e3052debdbe63c0815770e426533540bd6a0a09bdbe63c02b2dc83b2c533540c01ce2c4bcbe63c087d569ee32533540
  bbox: [-157.961772, 21.3247914, -157.9605389, 21.3253336]
publishable: false
---

# 84000925 - Battery Hasebrouck

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE,
held pending independent judge. No JUDGE.md (judge is a separate agent).

## Evidence

Battery Hasebrouck (1915): massive one-story concrete battery, earth berm toward ocean and over top, two gun-mount locations for four 12-inch mortars each; field survey concrete portion 470x100 ft. Photos viewed: four circular firing points in a rectangular mortar court, firing-unit/platform and firing-circuit detail. Modelled as documented structure form: low concrete platform/court, four circular mortar firing points, traverse/magazine blocks, ocean-side earth berm.

## Match decision

Named candidate 667760dd 'Battery Hasebrouck' (exact name convergence) despite 164 m from NRHP point and score 0; nearest hangar footprint rejected as wrong identity. Footprint 6031 m2 is the whole battery/berm complex, larger than concrete portion.

Footprint problem: footprint_problem: large/merged battery+berm footprint (6031 m2); model is documented structure form rooted in it, not a building extrusion.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

## Palette / heights

Eave 2.2 m, total 5.0 m. Wall [0.72, 0.7, 0.64, 1], roof [0.42, 0.48, 0.36, 1],
accent [0.28, 0.28, 0.26, 1], texture ashlar. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Mortar pit positions/count simplified from photo (four firing points shown; text says two mounts of four); berm profile and magazine interiors not documented in excerpt; heights estimated.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.70, verdict
HELD. Four firing points enlarged to photo scale (r11.4 m rim, r10.6 m dark firing circle, inner platform, central mortar mount with four mortar blocks) filling the court; court rebuilt as tiled flat concrete slab with prism cap removed, eliminating fan-triangulation artefacts; traverse/magazine blocks with paired magazine doors and earth-cover roofs; ocean berm rebuilt with stepped profile.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
