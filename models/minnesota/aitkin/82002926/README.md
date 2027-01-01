---
nrhp_ref: '82002926'
name: Northern Pacific Depot
state: minnesota
county: aitkin
city: Aitkin
address: 20 Pacific St., SW
gers_id: 88a664e0-4a77-4925-bffa-808f7e0060f3
overture_version: 1
status: finished
held_reason: null
lon: -93.70775536
lat: 46.53157029
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002926
sculpt: sculpt.py
anchor:
  lon: -93.70775536
  lat: 46.53157029
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000aff83c354d6d57c000a71c380c444740132ba3914f6d57c0a070d1240c4447409cb289824f6d57c05b2ca0ab084447401a958a7c4d6d57c0fc2367bc084447405b56067a4d6d57c02bf0ba2308444740da9a632f4a6d57c0c6e2923e08444740ce797c314a6d57c090e33dbd08444740f3b4577a486d57c0dedca9ca084447406a2d7189486d57c059d878550c444740e6d2533f4a6d57c0771f36470c444740a411d8414a6d57c0b2930bdf0c4447406d37c1374d6d57c0d6dfb7c60c444740aff83c354d6d57c000a71c380c444740
  bbox:
  - -93.7079815
  - 46.5314984
  - -93.7075487
  - 46.5316428
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002926 — Northern Pacific Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1915-16 Northern Pacific Depot Mission Revival: rectangular brick, concrete foundation, 1.5-storey gable-roofed central office flanked by 1-storey hip-roofed wings, rectangular bay track side, gabled dormers/fanlights, stone watertable, regularly spaced rectangular windows, red clay tile roof, scalloped parapeted gable ends, brick platform. Photo viewed (S facade, mission gables, chimney).

## Match decision

chosen candidate idx0 score 63.8 dist 1.2m area 447.0m2 margin_vs_other 55.3 sources OpenStreetMap name=Northern Pacific Depot; footprint 33.1x16.0m at 0deg. Anchor = footprint ring vertex-mean (-93.70775536, 46.53157029), never the NRHP point [-93.70777736599996, 46.531651734000036].
Identity: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.1×16.0 m on footprint axes (u at 0°, centre offset -0.75,0.03), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 4.4 m / total 7.6 m from nomination form and photo proportion.
Palette wall [0.55, 0.3, 0.24, 1] roof [0.58, 0.26, 0.18, 1] accent [0.82, 0.78, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002926 (mn17j, independent judge, not sculptor)

Scores: 3.5/4/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: scalloped Mission parapets are tall narrow stepped boxes at the centre-block ends, not curved scalloped gable parapets with fanlights
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
1.5-storey gabled central office flanked by 1-storey hip wings, red clay tile roof, brick walls, stone watertable band, regularly spaced windows, gabled dormers, track-side bay and brick platform all match the photo; named footprint score 63.8 dist 1.2m. Chimney (8.6m) overshoots the stated 7.6m total height. Platform extends beyond the footprint on one side only.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
