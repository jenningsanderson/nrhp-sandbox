---
nrhp_ref: '80001230'
name: Schley County Courthouse
state: georgia
county: schley
city: Ellaville
address: GA 26
gers_id: cff07812-8a3b-4fac-b39e-babf22a0e481
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.30912093
lat: 32.23789093
eave_height_m: 7.2
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001230.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001230.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001230
sculpt: sculpt.py
anchor:
  lon: -84.30912093
  lat: 32.23789093
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b077da75ca1355c03b12d495741e4040b077da75ca1355c013fbbac2711e4040f89fa124c91355c013fbbac2711e4040f89fa124c91355c0381f8df96f1e4040bfaa69cdc51355c00e72cdd36f1e4040d6d52eb7c51355c0409bc184761e4040f89fa124c91355c06a4881aa761e4040e074dc3ac91355c03b12d495741e4040b077da75ca1355c03b12d495741e4040
  bbox:
  - -84.3092322
  - 32.2377877
  - -84.3089426
  - 32.2379964
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001230 — Schley County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text PDF only; Photos PDF not digitized (placeholder))

Romanesque two-story courthouse (Golucke & Stewart), brick with stone/pressed-metal trim, cross plan, rectangular block, hipped roof with intersecting gables, central two-stage tower with open belvedere and clock dormers in pyramidal cap, corner turrets on tower and building corners, round-arch and rectangular windows both stories, stringcourse between floors, facade matching two-story pedimented pavilions framing projecting one-story closed entrance porch with round-arch door, triple blind arcades with pilasters on pavilion second floor. Photos PDF not digitized - text only.

## Match decision

Chosen GERS `cff07812-8a3b-4fac-b39e-babf22a0e481` v4, score 90.0, dist 0.0 m,
area 513.0 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, margin 73.3; 513.0m2 main block 19.7x23.1m + west projection (U-10.5..-2.9,V-4.9..4.6) read as entrance-porch side; facade orientation inferred, flagged.
Anchor = footprint ring vertex-mean (-84.30912093, 32.23789093), never the NRHP point
(-84.30899144499995, 32.237834863000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Brick Romanesque block, hip+intersecting gable, west closed entrance porch between pedimented pavilions with triple blind arcades, corner turrets, two-stage central tower with belvedere/clock/pyramidal cap. Facade=west inferred from footprint projection, flagged.

Heights eave 7.2 m / total 14.8 m from nomination stories/form
and photo proportion; Overture height 5.343324184417725 checked. Palette wall
[0.56, 0.33, 0.27, 1], roof [0.34, 0.34, 0.36, 1], accent [0.72, 0.66, 0.56, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Made cross plan readable with projecting north/south transept wings and raised intersecting gable, pushed pedimented west pavilions proud, and enlarged triple blind arcades with pilasters. Facade orientation remains text-only inference, flagged.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/schley/80001230

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and text-only evidence (Photos PDF not digitized) from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: cross plan is not readable in the rectangular block and facade orientation is inferred from the west footprint projection; pedimented pavilions/triple blind arcades are weak against the hip+intersecting-gable roof
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only, labelled as such. Score 90 point-in-footprint, 513.0 m2 main block + west entrance-porch projection. Corner turrets, two-stage central tower with open belvedere/clock dormers/pyramidal cap, stringcourse, round-arch+rectangular windows and brick/stone-trim palette present. Regression/detail: turret/tower silhouette reads; blind-arcade regularity and closed-porch round-arch door are the weak details.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: facade orientation remains inferred from the west footprint projection and the cross plan, though transepts now project, reads as a messy intersecting-roof mass with the central tower sunk behind it
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Text-only (Photos PDF not digitized). Corner turrets, two-stage tower with belvedere/clock dormers/pyramidal cap, stringcourse, round-arch+rectangular windows, pedimented pavilions and enlarged triple blind arcades are present per description. Regression/detail: turret silhouette reads; blind-arcade/closed-porch detail and roof intersections are the weak points; no improvement in mean over stage 3.
