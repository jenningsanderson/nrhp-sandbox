---
nrhp_ref: "83003557"
name: Sinclair, Dr. Archibald Neil, House
state: hawaii
county: Honolulu
city: Honolulu
address: 2726 Hillside Ave.
gers_id: 4ca2d685-73df-47c7-8814-5409968fb9b6
status: held
held_reason: "independent re-judge HELD mean 2.90; X-muntin glazing persists; assumptive match score 32.5<34"
footprint_problem: unsure-match
lon: -157.8159905
lat: 21.31126
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003557
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 3.0, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: unsure-match
  held_reason: "independent re-judge HELD mean 2.90; X-muntin glazing persists; assumptive match score 32.5<34"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8159905
  lat: 21.31126
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000500000003b4ad661dba63c0d7a19a92ac4f3540273108ac1cba63c0aab9dc60a84f35402d228ac91bba63c04679e6e5b04f354009a52f841cba63c07461a417b54f354003b4ad661dba63c0d7a19a92ac4f3540
  bbox: [-157.816089, 21.311163, -157.815892, 21.311357]
publishable: false
---

# 83003557 - Sinclair, Dr. Archibald Neil, House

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

Two-story Colonial Revival wood-frame house (2811 sq ft), horizontal lap siding, wide trim, 8/1 double-hung sash, east verandah wrapping south side with balcony above, two covered porches with Doric columns, lava-rock/redwood-pile foundation, gabled moderate-pitch asphalt roof with wide eaves (continuation sheet). Photos: front (looking north) and rear exterior + interiors viewed; B/W, colours assumed.

## Match decision

Nearest candidate 4ca2d685, 7.5 m, score 32.5 with large margin over next (11.1); 212 m2 rectangle 18.2x11.6 m consistent with main house plus verandah. Assumptive nearest<=25 m convergence, flagged. Detached maid's quarters/garage and bombshelter not modelled.

Footprint problem: assumptive nearest-footprint match (score 32.5 <34); ML rectangle may include verandah/balcony projection.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

## Palette / heights

Eave 6.2 m, total 8.8 m. Wall [0.93, 0.91, 0.85, 1], roof [0.45, 0.42, 0.4, 1],
accent [0.2, 0.28, 0.24, 1], texture clapboard. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Roof form partly inferred from front photo (centre front gable + hip-like side slopes); rear elevation detail sparse; colours from B/W assumed warm white.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.90, verdict
HELD. Hip roof replaced with moderate-pitch gable (wide eaves) plus front cross-gable, removing hip/gable muddle; windows narrowed with fine 8/1 sash muntin bars and lighter glass accent; verandah enclosed with sliding-glass panels/doors between thickened Doric columns (r0.24, capitals); balcony deck with rails on three sides; west covered porch on Doric columns added; lava-rock foundation band and redwood piles; wide trim/corner boards.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
