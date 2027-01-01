---
nrhp_ref: 09000268
name: Gilleland, Boyd and Sallie, House
state: georgia
county: dawson
city: Dawsonville
address: 3 Shepard's Ln.
gers_id: 63b76986-3f28-4916-af35-54e0d761cfc6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest, score 26.6
lon: -84.11942242
lat: 34.41617042
eave_height_m: 3.7
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000268
sculpt: sculpt.py
anchor:
  lon: -84.11942242
  lat: 34.41617042
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa23b149a30755c04ce94fd147354140e01a8e9da60755c0537eada6463541409f5caed9a50755c0d86e7143423541403c2de4b6a20755c07e09cb8e43354140fa23b149a30755c04ce94fd147354140
  bbox:
  - -84.1195444
  - 34.4160847
  - -84.1193063
  - 34.4162542
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest, score 26.6
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000268 — Gilleland, Boyd and Sallie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1929 Craftsman bungalow: 1.5-story frame weatherboard, side-gable with projecting front-gable porch roof + front-gable dormer (tripartite windows), wide overhanging eaves/knee braces/exposed rafters, full-width porch extending to porte cochere on thick brick piers with marble caps, paired Craftsman windows, external north chimney + two rear internal chimneys, lightning rods. Photos 1,3 viewed.

## Match decision

Nearest 13.4m score26.6 area279.8 height4.53 fits bungalow+porch; second 15.8m/390.5m2 long40.9m bbox rejected. Assumptive nearest<=25m, identity_held. Chosen GERS `63b76986-3f28-4916-af35-54e0d761cfc6` v2, score 26.6,
dist 13.4 m, area 279.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-84.11942242, 34.41617042), never the NRHP point
(-84.11935006299996, 34.41599054500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-9, 9, -6.5, 6.5) (u0,u1,v0,v1) on footprint axes
   (u at -168.1°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): rear chimneys embedded in the roof slope (no longer floating), external chimney to ground, flat porch slab replaced by shed porch roof with projecting front-gable porch roof extending to the porte cochere on slimmer marble-capped brick piers; paired Craftsman front windows.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 3.7 m / total 7.0 m from nomination form and
photo proportion. Palette wall [0.82, 0.78, 0.68, 1] roof [0.32, 0.3, 0.28, 1] accent [0.45, 0.25, 0.18, 1],
texture weatherboard. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/dawson/09000268

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: two rear chimneys float detached in air beside the roof and the full-width porch is a flat slab on oversize red piers instead of a projecting front-gable porch roof extending to a porte cochere
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photos 1,3 viewed. Side-gable 1.5-story Craftsman bungalow mass, dormer and porch are present in kind, but paired Craftsman windows, tripartite porch/dormer windows, wide overhanging eaves with knee braces/exposed rafters, marble-capped brick piers and lightning rods are weak or absent; door hidden under porch slab. Weatherboard/dark asphalt palette plausible. Assumptive nearest 13.4 m, area/height fit the bungalow, identity_held noted. Regression/detail: floating chimneys are a clear silhouette defect; window rhythm barely readable.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: full-width porch still reads as a dark merged roof slab on oversize red piers, with paired Craftsman windows, tripartite dormer/porch windows and knee-brace/rafter detail barely legible
footprintProblem: none

Section 7 + photos 1,3: side-gable 1.5-story Craftsman mass, dormer, porch/porte-cochere present in kind; rear chimneys now embedded in roof slope (floating-chimney defect fixed) and external chimney reaches ground. Weatherboard/dark-shingle palette plausible. Regression/detail: no floating silhouette elements now, but window rhythm remains sparse and piers oversize.
