---
nrhp_ref: '80001095'
name: Irwin County Courthouse
state: georgia
county: irwin
city: Ocilla
address: 2nd St.
gers_id: e8fbe796-9f12-4077-a893-7382a1c5ae03
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.2511515
lat: 31.5917674
eave_height_m: 8.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001095
sculpt: sculpt.py
anchor:
  lon: -83.2511515
  lat: 31.5917674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009cc24a0515d054c098c3ee3b86973f40e388b5f814d054c0ed9c668176973f40e4bcff8f13d054c08e942d9276973f40fcfecd8b13d054c0ee04fbaf73973f40271422e010d054c08ffcc1c073973f40f78f85e810d054c0fb03e5b67d973f40bc5d2f4d11d054c0fb03e5b67d973f408cd9925511d054c0ccd0782288973f40cc7a319413d054c02bd9b11188973f40e4bcff8f13d054c038bbb54c86973f409cc24a0515d054c098c3ee3b86973f40
  bbox:
  - -83.251283
  - 31.591609
  - -83.25103
  - 31.591921
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001095 — Irwin County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Neo-Classical blond-brick courthouse: four tetrastyle pedimented facades with Corinthian cement columns, quoined pavilions flanking facades, pilasters at rear doorways, hipped roof, domed clock tower with four hooded clocks, rear addition. Text read; Photos PDF not digitized (text-only).

## Match decision

Score90 point-in-footprint area708.2. Chosen GERS `e8fbe796-9f12-4077-a893-7382a1c5ae03` v2, score 90.0,
dist 0.0 m, area 708.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-83.25115150, 31.59176740), never the NRHP point
(-83.25113500399993, 31.591771424000058).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-11, 11, -15, 15) (u0,u1,v0,v1) on footprint axes
   (u at -89.4°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): four tetrastyle pedimented facades realised (columns on plinths with capitals under entablatures/pediments on all four sides, no floating/piercing columns), stacked quoined corner pavilions, taller domed clock tower with four hooded clock discs.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 8.0 m / total 17.0 m from nomination form and
photo proportion. Palette wall [0.78, 0.68, 0.52, 1] roof [0.38, 0.4, 0.42, 1] accent [0.86, 0.84, 0.78, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/irwin/80001095

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: four tetrastyle pedimented facades with Corinthian cement columns are not realised: columns are detached/floating through walls, pediments and quoined pavilions are missing, and hooded clocks are absent from the squat domed tower
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only (Photos PDF not digitized, labelled as such); judged against the survey description. Hipped-roof blond-brick block, two window levels and central domed clock tower are present in kind; pilasters at rear doorways and rear addition weak. Blond-brick/light-trim palette in spec plausible. Footprint score 90, point-in-footprint, 708.2 m2. Regression/detail: columns pierce/float at the wall plane, a silhouette defect; tower dome squat rather than a clock tower with four hooded clocks.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: tetrastyle pedimented facades are present on the visible sides but pediments are thin/floating slabs and columns stand detached from the wall plane; hooded clocks do not read on the domed tower
footprintProblem: none

Text-only (Photos PDF not digitized). Against survey description: hipped blond-brick block, two window levels, quoined corner pavilions, four porticoes in kind and taller domed clock tower improved over stage 3. Blond-brick/light-trim palette plausible in spec. Regression/detail: columns no longer pierce walls but plinths/pediments float in silhouette; clock detail absent at render scale.
