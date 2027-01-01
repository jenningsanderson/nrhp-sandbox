---
nrhp_ref: '80001010'
name: Dawson County Courthouse
state: georgia
county: dawson
city: Dawsonville
address: Courthouse Sq.
gers_id: 0dabae64-604b-4652-831d-ecbc4d78878e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.11905257
lat: 34.4212945
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001010
sculpt: sculpt.py
anchor:
  lon: -84.11905257
  lat: 34.4212945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000025c6d743a00755c0278925e5ee35414084fc2257a00755c0bd9c233ceb354140ba432f489f0755c0b164332ceb354140571465259c0755c046f6f708eb354140e09b4b169c0755c044a2d0b2ee35414043cb15399f0755c01b5135d5ee35414025c6d743a00755c0278925e5ee354140
  bbox:
  - -84.1191614
  - 34.4212352
  - -84.1189018
  - 34.421353
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001010 — Dawson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1850s Carpenter-style courthouse, contract 50x36ft (15.2x11m), plain gabled roof, cross plan (1958 addition closed one arm), 9/9 windows, transomed double doorway, four interior chimneys, red brick painted cream in 1977. Text + small survey photo viewed.

## Match decision

Named 'Dawson County Historic Courthouse' score70.5 dist5.6m area290 (includes 1958 addition); modern courthouse 141m rejected. Chosen GERS `0dabae64-604b-4652-831d-ecbc4d78878e` v3, score 70.5,
dist 5.6 m, area 290.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-84.11905257, 34.42129450), never the NRHP point
(-84.11891429099995, 34.42139785100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-8, 8, -5.5, 5.5) (u0,u1,v0,v1) on footprint axes
   (u at -1.5°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): regular 9/9 sash module at identical size/heights on front, back, gable end and 1958 addition (no staggered/sparse openings), transom over the double doorway; plain massing unchanged.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 6.6 m / total 9.2 m from nomination form and
photo proportion. Palette wall [0.84, 0.78, 0.66, 1] roof [0.35, 0.33, 0.3, 1] accent [0.3, 0.32, 0.35, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/dawson/80001010

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: openings are sparse and staggered instead of regular 9/9 sash with a transomed double doorway on the plain gabled courthouse
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 text + small survey photo viewed. Gabled mass at about contract size (50x36 ft) with cross-plan/1958 addition block and interior chimneys is credible and plain as documented; cream-painted brick palette matches 1977 painting. Named candidate score 70.5 at 5.6 m, 290 m2 including addition. Regression/detail: visible windows sit at irregular heights/sizes, a regularity regression; chimneys present, no invented ornament, which suits the Carpenter-style plainness.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: plain gabled massing is credible but openings remain sparse/diamond-clipped on the gable end and the transomed double doorway does not read in the render
footprintProblem: none

Section 7 text + small survey photo: 50x36 ft plain gabled courthouse, cross-plan/1958 addition and interior chimneys credible; 9/9 sash now regular in size/height on visible elevations, fixing stage-3 stagger. Cream-painted brick palette matches documented 1977 painting. Regression/detail: window regularity improved, no invented ornament (suits Carpenter plainness); mean just below pass bar.
