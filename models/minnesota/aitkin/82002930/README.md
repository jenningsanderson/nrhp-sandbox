---
nrhp_ref: '82002930'
name: Arthyde Stone House
state: minnesota
county: aitkin
city: McGrath
address: CR 27
gers_id: 34dbc141-05ab-4a62-a9a9-06d304b4168d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.089472
lat: 46.35438733
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002930
sculpt: sculpt.py
anchor:
  lon: -93.089472
  lat: 46.35438733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000038f6ecb94557c06d205d6c5a2d47408a213999b84557c06d205d6c5a2d47408a213999b84557c06a50340f602d4740be141e34bb4557c06a50340f602d4740be141e34bb4557c0f5bbb0355b2d47400038f6ecb94557c0f5bbb0355b2d47400038f6ecb94557c06d205d6c5a2d4740
  bbox:
  - -93.089551
  - 46.354322
  - -93.089392
  - 46.354494
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002930 — Arthyde Stone House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Early-1920s Arthyde Stone House: 1.5-storey bungaloid almost entirely fieldstone, elevated foundation, low-pitched gable roof/extended eaves/craftsman brackets/exposed rafter tails, shingled gable dormer south(front), hipped dormer north (later), basically square plan, stone gable enclosed porch east side of south facade, central rear projecting section, rectangular east bay, concrete watertable, irregular 2/1 windows. Photo viewed.

## Match decision

chosen candidate idx0 score 25.5 dist 14.5m area 217.8m2 margin_vs_other 25.5 sources Microsoft ML Buildings name=None; footprint 19.0x12.2m at 90deg. Anchor = footprint ring vertex-mean (-93.08947200, 46.35438733), never the NRHP point [-93.08963649499998, 46.35460982600006].
Identity: identity_held: score 25.5 nearest 14.5m, sole standing structure at Arthyde, assumptive; footprint L-shape longer than square-plan description, awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.0×12.2 m on footprint axes (u at 90°, centre offset 2.28,-0.04), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 4.2 m / total 7.6 m from nomination form and photo proportion.
Palette wall [0.52, 0.46, 0.38, 1] roof [0.45, 0.42, 0.4, 1] accent [0.7, 0.62, 0.5, 1] texture stone.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002930 (mn17j, independent judge, not sculptor)

Scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: assumptive match (score 25.5, nearest 14.5m) whose L-shaped 19.0x12.2m footprint contradicts the documented basically-square plan; model stretches a long gable block over it
footprintProblem: unsure-match
leaveOffMap: identity not established - sole-structure assumption at 14.5m with plan-shape contradiction, verify before publishing

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Fieldstone texture/palette, low-pitched gable with extended eaves and craftsman brackets, enclosed stone porch, east bay, concrete watertable and a dormer are attempted, but windows float on bbox segments off the inset walls, the south shingled gable dormer is approximated on the slope, the north hipped dormer is missing, irregular 2/1 rhythm is regularised, and a chimney is added that the evidence summary does not document. Photo shows a compact square stone house; the model is a long block - plan, not detail, is the problem.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
