---
nrhp_ref: '88000606'
name: Statenville Consolidated School
state: georgia
county: echols
city: Statenville
address: GA 94
gers_id: 0bf7554f-05f6-4648-b111-4e4f725785cc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; merged 3415.8m2 footprint, sub-block boundaries identity_held
  (final judge; no leaveOffMap)
lon: -83.02443921
lat: 30.70283292
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000606
sculpt: sculpt.py
anchor:
  lon: -83.02443921
  lat: 30.70283292
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000038656ebe91c154c0c4b5357dd1b33e40e30973718ac154c0d8d07245ceb33e40b92ea1278ac154c069723106d6b33e400b24287e8cc154c0f76e980dd7b33e40a7eb89ae8bc154c0e010aad4ecb33e40409072e68dc154c02114a5ceedb33e408856ddd98dc154c0d9ebdd1fefb33e40882b67ef8cc154c0c11fd9b7eeb33e40eedc6a8c8cc154c092ec6c23f9b33e40ff13121f8ec154c0aa1496d3f9b33e40580053068ec154c0f0445a74fcb33e40e62acc318fc154c0a20337f7fcb33e4063bfdd488fc154c098bd1182fab33e409ee85f3791c154c097d17e5afbb33e4051aad8f390c154c088c32d7a02b43e40a32996b693c154c07b29e1ae03b43e40d20957f693c154c0a20337f7fcb33e40d070146a97c154c013431779feb33e4023cb93b597c154c0d5438f73f6b33e401327f73b94c154c03b8501f0f4b33e40d795e01e95c154c04dfeddf1dcb33e402c58f49892c154c0f58a02d8dbb33e4014ff1c8b92c154c06bcfd14fddb33e4038efa42a92c154c05964e025ddb33e405622f54391c154c017c38b74f5b33e40c8c969f48fc154c0ee8b95e2f4b33e40802e75eb90c154c0370affd8dab33e40a4326a6391c154c04370010ddbb33e4038656ebe91c154c0c4b5357dd1b33e40
  bbox:
  - -83.0248846
  - 30.7023662
  - -83.0240573
  - 30.7031812
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; merged 3415.8m2 footprint, sub-block boundaries identity_held
    (final judge; no leaveOffMap)
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000606 — Statenville Consolidated School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text+Photos PDFs viewed (Photos 1-5 exterior))

1931 one-story textured red-brick Collegiate Gothic consolidated school (Lloyd Greer), concrete foundation, asphalt multi-hipped roof, recessed arched entryways with gabled parapets, SCS cartouche over front (north) entrance, original window openings with replaced sash, 1938-39 additions in smooth red brick, auditorium wing. Photos 1-5 viewed (main entrance facing south camera, east additions, auditorium wing/entrance, rear).

## Match decision

Chosen GERS `0bf7554f-05f6-4648-b111-4e4f725785cc` v2, score 90.0, dist 0.0 m,
area 3415.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, margin 74.8; 3415.8m2 footprint is the merged attached school complex (original + additions), not a single block - modelled as the attached multi-hipped complex within the footprint, flagged merged/complex.
Anchor = footprint ring vertex-mean (-83.02443921, 30.70283292), never the NRHP point
(-83.02455481499999, 30.70289940300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Three attached one-story brick ranges with multi-hipped asphalt roofs following the merged footprint sub-blocks; arched north entry with gabled parapet and cartouche plaque; regular classroom window rhythm. Sub-block boundaries inferred from footprint/photo, flagged.

Heights eave 3.8 m / total 6.6 m (stage-5 steepened hips) from nomination stories/form
and photo proportion; Overture height 3.7925992012023926 checked. Palette wall
[0.55, 0.3, 0.24, 1], roof [0.32, 0.3, 0.3, 1], accent [0.18, 0.2, 0.22, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Separated the four overlapping slabs into narrower ranges with courtyard gaps, steepened multi-hipped roofs (ridge 6.6 m), regularised/enlarged classroom windows, and enlarged recessed arched entries with projecting gabled parapets and SCS cartouche plaque. Merged-footprint identity_held remains.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/echols/88000606

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and photos 1-5 exterior viewed from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: four overlapping one-story slabs (64x25, 41x41, 42x49, 14x25 m) fill the merged campus footprint as a solid mass; multi-hipped roofs read as flat caps and the recessed arched entries with gabled parapets / SCS cartouche do not read
footprintProblem: wrong-shape

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photos. Textured/smooth red-brick palette and asphalt roof correct in kind, but classroom window rhythm is sparse/irregular for a consolidated school and original-vs-1938-39 addition / auditorium-wing differentiation is lost in the overlapping blocks. Match score 90 point-in-footprint, 3415.8 m2 merged original+additions; model overfills sub-block boundaries (identity_held in README). Regression/detail: windows irregular and undersized; no chimney/signage issue, cartouche plaque not legible as silhouette detail.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: separated ranges still read as vast low slabs with shallow flat-cap roofs; classroom windows remain sparse/small on long walls vs photos 1/3/5, and gabled-parapet arched entries/SCS cartouche are barely legible at campus scale
footprintProblem: wrong-shape

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Stage-5 courtyard gaps improve on stage-3 solid mass and multi-hipped form/entry parapets are present in kind, but original vs 1938-39 addition/auditorium differentiation and window rhythm do not read. Merged 3415.8 m2 footprint, sub-block boundaries identity_held. Regression/detail: no spurious chimney/signage; cartouche still not a legible silhouette detail; windows regular in intent but undersized.
