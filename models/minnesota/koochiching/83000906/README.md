---
nrhp_ref: '83000906'
name: Finstad's Auto Marine Shop
state: minnesota
county: koochiching
city: Ranier
address: 3475 Finstad Ln.
gers_id: c59ee435-f55e-4c7e-b6de-bedcaa841ca6
overture_version: 1
status: finished
held_reason: null
lon: -93.34761995
lat: 48.6157847
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000906
sculpt: sculpt.py
anchor:
  lon: -93.34761995
  lat: 48.6157847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e6b809ad3d5657c09fa5d01ed44e48407a5567b5405657c0ab67f79ad44e48400e9f7422415657c0ef3a1bf2cf4e48407b02171a3e5657c0e378f475cf4e4840e6b809ad3d5657c09fa5d01ed44e4840
  bbox:
  - -93.3477255
  - 48.6157062
  - -93.3475144
  - 48.6158632
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000906 — Finstad's Auto Marine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1911 Finstad's Auto Marine Shop (name in nomination Finsted's): rectangular gable-roofed 1.75-storey concrete-block boat works, 6/6 double-hung windows singly/grouped, large double doorway on alley side; photos show S gable front with large sliding/double door, sign boards above, two upper windows flanking boarded centre, E long side large shop windows + gabled dormer, dark roof. Photos viewed.

## Match decision

chosen candidate idx0 score 90.0 dist 0.0m area 218.8m2 margin_vs_other 64.7 sources OpenStreetMap name=None; footprint 15.5x17.4m at 0deg. Anchor = footprint ring vertex-mean (-93.34761995, 48.61578470), never the NRHP point [-93.34761023999994, 48.61585374300006].
Identity: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×17.4 m on footprint axes (u at 0°, centre offset 0.0,0.0), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 5.6 m / total 8.6 m from nomination form and photo proportion.
Palette wall [0.62, 0.6, 0.55, 1] roof [0.22, 0.22, 0.24, 1] accent [0.35, 0.3, 0.25, 1] texture concrete_block.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 83000906 (mn17j, independent judge, not sculptor)

Scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: rectangular block overfills the footprint (15.5x17.4m bbox vs 218.8m2 polygon) and sign boards are blank slabs with no lettering
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Gable-front 1.75-storey concrete-block massing, large double/sliding door on the gable front, two upper windows flanking a centre opening, lower side window, east long-side shop windows and gabled dormer, dark roof and both sign boards (upper accent, lower trim) match the photo well; concrete-block texture/palette right. Centre upper opening is modelled as a window where the photo shows it boarded/sign-covered. Footprint identity is strong (score 90, dist 0) but the solid rectangle fills polygon notches, hence footprint 3.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
