---
nrhp_ref: '100003145'
name: Catalina Foothills Estates Job No. 399 House
state: arizona
county: pima
city: Tucson
address: 4950 N Calle Colmado
gers_id: 83373358-f3c1-4dc0-b48e-71be975e1176
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93206898
lat: 32.2980917
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003145
sculpt: sculpt.py
anchor:
  lon: -110.93206898
  lat: 32.2980917
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000076c6f7c5a5bb5bc0bcdfb25428264040981d3dd9a8bb5bc0b26087d62f264040c7116bf1a9bb5bc05fc4888e2e264040a338ec63aabb5bc0f9f8dfa52f2640409c72e030acbb5bc024c67c8a2d26404043ff0417abbb5bc0671d9fda2a2640408093b76da9bb5bc0bfa4e7cc2c2640402e5915e1a6bb5bc0b17fe893262640407505db88a7bb5bc0a5619dcf25264040e1a76043a6bb5bc07dee5fb422264040289f7994a5bb5bc059880e812326404088c157cfa4bb5bc036b863a021264040715413e9a3bb5bc0d6f1a9ad222640403b55be67a4bb5bc05f1734e3232640404dc34bcba3bb5bc01d3c139a242640400ba30f4ca4bb5bc08d1fcfd325264040ff678302a5bb5bc0e109bdfe242640408d92fc2da6bb5bc06f5c10db2726404076c6f7c5a5bb5bc0bcdfb25428264040
  bbox:
  - -110.9323847
  - 32.2979012
  - -110.9318722
  - 32.2983349
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003145 — Catalina Foothills Estates Job No. 399 House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

1940 Joesler CFE Job 399 one-story Regional Eclectic L-plan shorter west wing, mortar-washed burnt-adobe walls, low-pitch Mission barrel clay-tile side-gable north facade, ~3ft eave overhang exposed rafters, wood beam lintels/brick sills, steel casements, five-light French entry doors, large fixed picture window, two decorative offset-brick chimneys (one wrought-iron weathervane), south Arizona Room window wall, 1969 parapet east addition subordinate. Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `83373358-f3c1-4dc0-b48e-71be975e1176` v2, score 90.0, dist 0.0 m,
area 608.4 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 608.4m2, margin 68 over 139m2 neighbour; L masses shrunk centred.
Second candidate: score 22.2, dist 17.8 m, area 139.0 m², GERS 08cdf14c-e680-4c5a-9d4a-6461714c016d.
Anchor = footprint ring vertex-mean (-110.93206898, 32.29809170), never the NRHP point
(-110.93207999999998, 32.298140000000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -47°, modelled 42×18 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): true L-plan: main bar + shorter cross-gabled west wing projecting south, notch Arizona Room glass wall, north picture window + French entry hierarchy with beam lintels/rafter tails, subordinate 1969 parapet addition, chimneys capped at total height; regression: tile roofs/two chimneys/weathervane retained.

Palette WALL=[0.68, 0.46, 0.32, 1]; ROOF=[0.54, 0.26, 0.16, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; texture "brick" — from documented
materials in Evidence. Heights eave 3.9 m / total 6.1 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100003145 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: L-plan with shorter west wing reads as parallel tile slabs; picture window/French entry/Arizona Room hierarchy not legible
footprintProblem: none

Critique: Side-gable mission tile with deep overhang, parapet 1969 addition, two chimneys with weathervane stem and mortar-washed adobe palette present; openings coded regularly but shard in render. Point-in-footprint with margin. Chimneys/weathervane exceed stated 6.1 m total.

Regression/detail check: No invented dormers/signage; window rhythm regular. Weathervane is documented, not a spire substitute; roof mass dominates walls.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: tile roof mass dominates and north picture-window/French-entry hierarchy is not legible in render; chimneys tiny and model height 6.5 m exceeds stated 6.1 m total
footprintProblem: none

Critique: True L-plan now: main bar plus shorter cross-gabled west wing, Arizona Room glass notch, subordinate parapet addition, mortar-washed adobe/mission-tile palette. But visible openings are near-absent from render angle and rafter/lintel detail does not read. Text-only evidence.

Regression check: Regression vs stage-3: parallel-slab read improved, tile/two chimneys/weathervane retained (weathervane documented, not spire); no invented dormers/signage, window rhythm cannot be verified where hidden.
