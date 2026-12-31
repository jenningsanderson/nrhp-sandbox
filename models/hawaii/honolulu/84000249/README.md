---
nrhp_ref: "84000249"
name: Oakley, George D., House
state: hawaii
county: Honolulu
city: Honolulu
address: 2110 Kakela Pl.
gers_id: e91a20e3-2614-4702-b36d-ac5f54e7c347
status: held
held_reason: "independent re-judge HELD mean 2.60; chimney 'O'/diamond triples illegible, X glazing; ML rectangle wrong-shape, split inferred"
footprint_problem: wrong-shape
lon: -157.825022
lat: 21.3043325
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000249
quality:
  verdict: HELD
  mean: 2.60
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 2.5, materials_color: 2.5, footprint_fit: 2.5}
  footprint_problem: wrong-shape
  held_reason: "independent re-judge HELD mean 2.60; chimney 'O'/diamond triples illegible, X glazing; ML rectangle wrong-shape, split inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.825022
  lat: 21.3043325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 01030000000100000005000000a298bc0166ba63c09677d503e64d3540a298bc0166ba63c0b1c05774eb4d35401f86562767ba63c0b1c05774eb4d35401f86562767ba63c09677d503e64d3540a298bc0166ba63c09677d503e64d3540
  bbox: [-157.825092, 21.304291, -157.824952, 21.304374]
publishable: false
---

# 84000249 - Oakley, George D., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE,
held pending independent judge. No JUDGE.md (judge is a separate agent).

## Evidence

Single-story masonry English-cottage house with below-grade second story, asymmetrical south facade, alcove entry between outset gable-roofed wing and large dog-leg lava-rock chimney with metal 'O', triples of diamond-paned lead-glass casements right of chimney and in wing, attached garage with lattice wall left of wing, mock half-timbers in wing gable, lateral asphalt gable roof with overhanging rounded thatch-like eaves. Front photo from SE + interiors viewed; B/W, colours assumed.

## Match decision

Top candidate e91a20e3 score 35.1, 4.9 m, 133 m2; margin over next house (31.4) small, flagged. Rectangle 14.5x9.2 m is consistent with cottage+garage; nearest<=25 m convergence.

Footprint problem: small score margin; ML axis-aligned rectangle, wing/garage/chimney split inferred from facade description.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

## Palette / heights

Eave 3.4 m, total 7.6 m. Wall [0.9, 0.86, 0.76, 1], roof [0.48, 0.42, 0.36, 1],
accent [0.3, 0.24, 0.2, 1], texture stucco. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Garage lattice and half-timbering simplified; below-grade story not modelled above ground; colours assumed.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.40, verdict
HELD. Chimney rebuilt as vertical tapered dog-leg lava-rock mass with coursing lines, metal 'O' disc and small chimney window on front face; diamond-paned casement triples right of chimney and in wing (diagonal muntins, no X); mock half-timbers (diagonal/vertical/horizontal) in wing gable; alcove entry with gablet between wing and chimney; garage lattice wall (diagonal lattice both ways) left of wing; rounded thatch-like eave rolls on main and wing roofs; below-grade story hinted with foundation band and small windows.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
