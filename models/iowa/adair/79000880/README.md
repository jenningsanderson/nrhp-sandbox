---
nrhp_ref: '79000880'
name: Warren Opera House Block and Hetherington Block
state: iowa
county: Adair
city: Greenfield
address: 156 Public Sq.
gers_id: c1c2e5c0-d41c-4670-88b4-3a37bb79aae0
status: held
held_reason: "HELD independent re-judge stage-5 mean 3.0: domed turret cap + populated elevations improve stage 3, but merged block footprint too-big west portion only; west pediment/awning/storefront/lunettes not legible in render, dome dark vs copper"
lon: -94.4575083
lat: 41.3048008
eave_height_m: 9.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000880.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000880.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000880
quality:
  verdict: HELD
  score: 3.0
  mean: 3.0
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "HELD independent re-judge stage-5 mean 3.0: domed turret cap + populated elevations improve stage 3, but merged block footprint too-big west portion only; west pediment/awning/storefront/lunettes not legible in render, dome dark vs copper"
  review_status: independent
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.4575083
  lat: 41.3048008
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000bf3d74e6439d57c06678fd9309a744406a8995d1489d57c060730e9e09a744405247c7d5489d57c045c82f7205a74440e0b3bffd4a9d57c0c245387705a744409ef243004b9d57c07039a80e03a7444081dfd0a5499d57c0b1fa230c03a74440ab5e7ea7499d57c094b99e8d01a74440ab3308bd489d57c0d67a1a8b01a7444034d2f7bf489d57c0cb06e3f1fea6444030ae02c6449d57c0fb8a7fe9fea644407e9065c1449d57c03a6865b103a74440071be8eb439d57c010e9b7af03a74440bf3d74e6439d57c06678fd9309a74440
publishable: false
---

# 79000880 - Warren Opera House Block and Hetherington Block

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, candidate). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos where digitized. Regular strip-built windows throughout (no bowtie/X), wall `baseColorFactor` set from stage 3. No generic generator, no photo textures. Index/county README are coordinator's; not touched here (only this building directory). Status **HELD** (same-agent second pass mean 2.9, not independent).

## Evidence

Warren Opera House Block and Hetherington Block, Greenfield (79000880). Evidence: nomination description + Photos viewed. 1896 two commercial blocks common entrance/stair, Opera larger north, Hetherington smaller south, both 2.5 stories full basement solid brick, large plate-glass ground + recessed entrances, tripartite facades slight centre frontispieces, rock-faced stone beltcourse over 2nd windows, lunette overpanels, small square windows/blind panels, parapet caps finials, Opera triangular pediment 'opera house' stone letters, Hetherington stone triangle, north round-arch windows, corner turret pressed metal decorative spandrels blind oculi copper dome finial. Opera store 80x44ft auditorium 82x44ft. Photo west elevation turret NW, awning. Footprint c1c2e5c0 merged 36x36m block incl Democrat/Hotel east: too-big, west portion modelled. Origin=vertex-mean.

## Match decision / footprintProblem

footprintProblem: **too-big**. HELD same-agent second pass; footprint merged block too-big, modelled west portion only. FOOTPRINTS in sculpt.py carries gersId/version/outline above; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows/storefronts at nomination bay counts.
3. Materials/refinement: parapet/cornice/bands, foundation, sign/awning/bracket detail. Candidate = stage 3.

## Palette / heights

1896 two 2.5-story brick blocks, west fronts, tripartite frontispieces, NW corner turret copper dome finial. Eave 9.6 m, total 14.2 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Modelled west portion of merged block footprint; turret dome conical approx, lunette/lettering token, awning simplified.
- Independent judge still owed; scores below are same-agent second pass, labelled as such, not fabricated as independent.

## Same-agent second pass (2026-12-31, not independent)

Scores massing 3.0, openings 3.0, features 3.5, materials 3.0, footprint fit 2.0; mean 2.9. Verdict HELD (pass bar mean>=3.5, no category <3, footprint>=3; plus match/coordinator issues above). Largest discrepancy: Modelled west portion of merged block footprint; turret dome conical approx, lunette/lettering token, awning simplified. Regression/detail: regular window rhythm checked in render, no irregular overlapping openings; silhouette features checked against nomination/photos where available. Full text in `JUDGE.md`.

## Stage 5 fix (2026-12-31, held pending re-judge)

Candidate = `rounds/stage-5.gltf` (= `candidate.gltf`, no-arg `sculpt.py`). Turret cap rebuilt as stacked-profile dome (was cone); east/south/north elevations populated with regular plate-glass + upper windows (were largely blank); lunette overpanels over west upper windows, blind-oculi bands, deeper awnings, larger OPERA HOUSE pediment with letter ticks. Merged footprint still too-big, west portion only. Status remains **held**, publishable false, pending independent re-judge of stage 5; stage-3 judge scores above are unchanged/not re-scored.
