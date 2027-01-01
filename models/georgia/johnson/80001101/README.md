---
nrhp_ref: '80001101'
name: Johnson County Courthouse
state: georgia
county: johnson
city: Wrightsville
address: Courthouse Sq.
gers_id: bbea8709-199c-4f8f-9014-1df06a9345b4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.71903998
lat: 32.72995825
eave_height_m: 7.4
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001101
sculpt: sculpt.py
anchor:
  lon: -82.71903998
  lat: 32.72995825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000056d1c4e006ae54c06064b8f0725d4040f1ac93e906ae54c01c469ca96b5d4040b170ed9f02ae54c0a5cd829a6b5d40404c35b39602ae54c0e9eb9ee1725d404056d1c4e006ae54c06064b8f0725d4040
  bbox:
  - -82.7191719
  - 32.7298463
  - -82.718908
  - 32.7300702
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001101 — Johnson County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text PDF only; Photos PDF not digitized (placeholder))

1895 Romanesque courthouse (Golucke & Stewart), brick painted sand colour with stone trim, entrances all four sides (none dominant), segmentally arched entries, four corner pavilions each with bracketed gable, first-floor segmental-arch windows, second-floor round-arch windows with emphasized keystones, pedimented wooden clock tower in three stages surmounted by small dome (later addition). Photos PDF not digitized - text only.

## Match decision

Chosen GERS `bbea8709-199c-4f8f-9014-1df06a9345b4` v2, score 90.0, dist 0.0 m,
area 601.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, margin 69.2; 601.8m2 near-square 24.8x24.8m fits four-pavilion plan.
Anchor = footprint ring vertex-mean (-82.71903998, 32.72995825), never the NRHP point
(-82.71914764699994, 32.73004979900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Sand-painted brick square block, four bracketed-gable corner pavilions, arched entries all sides, segmental/round-arch window tiers, three-stage clock tower with dome. Roof form inferred text-only, flagged.

Heights eave 7.4 m / total 15.5 m from nomination stories/form
and photo proportion; Overture height 8.621551513671875 checked. Palette wall
[0.72, 0.6, 0.46, 1], roof [0.36, 0.35, 0.36, 1], accent [0.45, 0.36, 0.28, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Raised three-stage pedimented wooden clock tower clear of hip roof (total 17.4 m) with enlarged clock faces, and enlarged corner pavilions projecting beyond corners with bracketed gables.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/johnson/80001101

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and text-only evidence (Photos PDF not digitized) from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: three-stage pedimented wooden clock tower with small dome reads squat/sunk into the hip roof and four corner pavilions do not project as bracketed-gable pavilions
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only, labelled as such. Near-square 24.8x24.8 m footprint (score 90, 601.8 m2) fits four-pavilion plan; segmentally arched entries all sides, first-floor segmental / second-floor round-arch window tiers and sand-painted brick with stone trim present in kind. Roof form inferred. Regression/detail: arch tiers regular, but tower stages/clock/dome silhouette and pavilion brackets are the weak details.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: hip roof form is inferred and window tiers (segmental first floor / round-arch second with keystones) are sparse and barely legible on the blank walls
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Text-only (Photos PDF not digitized). Stage-5 three-stage pedimented clock tower now rises clear of the roof with enlarged clock faces and corner pavilions project with bracketed gables; segmentally arched entries on all sides and sand-painted brick/stone trim present. Near-square footprint fits four-pavilion plan. Regression/detail: tower/dome silhouette improved, arch regularity held; mean below pass bar.
