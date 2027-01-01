---
nrhp_ref: '73000736'
name: Hepburn, Col. William Peters, House
state: iowa
county: Page
city: Clarinda
address: 321 W. Lincoln St.
gers_id: 7ae94b3a-d8af-48ee-9cfd-4d4b523ccd0a
status: finished
held_reason: ""
footprint_problem: none
lon: -95.04173040
lat: 40.74178228
eave_height_m: 7.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000736
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: ""
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.04173040
  lat: 40.74178228
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000700000049601855abc257c0ee5d83bef45e44403cf14174adc257c0ac9c07c1f45e444030d05a76adc257c0026553aef05e4440b55ec257aac257c0af66f8aaf05e4440563f8056aac257c01f5e21bdf25e4440de1fef55abc257c048ddcebef25e444049601855abc257c0ee5d83bef45e4440
  bbox: [-95.0418396, 40.7417183, -95.0416336, 40.7418480]
publishable: true
---

# 73000736 - Hepburn, Col. William Peters, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/description. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here. Status: **finished, PASS (independent re-judge stage 5, mean 3.50)** (stage-5 fix applied). Nomination Text+Photos PDFs fetched cache-first from NPS
pdfhost (paced, sequential) into the shared Iowa nps-cache and read/viewed,
except where noted not digitized.

## Evidence

Two-storey frame house (Hepburn residence c.1867-1916), sand-brick foundation, dark-green bevel siding with white trim/corner boards (originally all white); gable on south end with E-W ridge and gable on west side with N-S ridge; one-storey flat-roofed veranda along east facade with mansard-roofed tower near its midpoint, bracketed mansard cornice, round projecting window surrounds in each tower face; west one-storey screened porch + NW wing; 4/4 sash with entablature heads, some louvered shutters; front door east, walk south to W. Lincoln St. Photos: front (south) and north view showing tower/maple.

## Match decision

**Reassigned**: index match `6746e52a` (123.8 m2, 2.0 m from NRHP point) rejected in favour of named footprint. Chosen `7ae94b3a` named William P. Hepburn House (186.0 m2, OSM+ML, centroid ~92 m NE of NRHP point): L outline = main block plus east veranda/tower block, north of W. Lincoln St. **footprintProblem: none**; sculptor footprint-fit estimate 3.5/5. Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py` docstring).
2. Openings/features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette wall [0.17, 0.29, 0.21, 1],
   roof [0.22, 0.22, 0.22, 1], accent [0.14, 0.17, 0.2, 1], texture clapboard. Eave
   7.0 m, total 12.0 m. Candidate was stage 3, HELD (independent judge mean 2.75/5).
4. Judge gate (stage 4, JUDGE.md): HELD below pass bar.
5. Stage-5 fix addressing the judge's largest discrepancy: louvered shutters and white entablature heads added to every sash on all four elevations (south upper, east, north, west; south lower already had shutters), white corner boards completed at all main-block and tower corners, bracketed mansard cornice completed on all tower faces, screened west porch given screen panels and posts. North/east window counts verified against photos/text and kept regular.
   Candidate = stage 5, PASS (independent re-judge stage 5, mean 3.50); no new scores
   claimed. Sculpt.py cleaned to a no-argument final-model script (no stage
   parameter); verified `rm candidate.gltf && uv run python sculpt.py`
   rewrites a candidate identical to `rounds/stage-5.gltf`, re-rendered
   to `render.png`.

## Gaps

- Tower position within veranda block estimated from text/photos; screened-porch detail simplified; north/east window counts regularised.
