---
nrhp_ref: '80001122'
name: Montgomery County Courthouse
state: georgia
county: montgomery
city: Mounty Vernon
address: Courthouse Sq.
gers_id: 9e0f7505-3920-4dea-b9a2-f0d2dec91750
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.5946489
lat: 32.17422305
eave_height_m: 7.6
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001122
sculpt: sculpt.py
anchor:
  lon: -82.5946489
  lat: 32.17422305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000779263a10ca654c06b9be27151164040aaf5d95c10a654c047d96cf651164040a47a21d310a654c02e5adb6f481640407017ab170da654c0521c51eb47164040779263a10ca654c06b9be27151164040
  bbox:
  - -82.5947769
  - 32.1740698
  - -82.5945209
  - 32.1743763
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 80001122 — Montgomery County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text PDF only; Photos PDF not digitized (placeholder))

Neo-Classical two-story courthouse (Alexander Blair), red and cream brick with granite/limestone trim, Doric tetrastyle front with projecting corner pavilions with brick quoins, double windows: 1st floor stepped flat-arch lintels, 2nd end pavilions projecting flat-arch lintels with brackets, 2nd centre round arches, octagonal dome with lantern in four stages, hooded clocks four directions, hipped roof sections, low brick coping around square. Photos PDF not digitized - text only.

## Match decision

Chosen GERS `9e0f7505-3920-4dea-b9a2-f0d2dec91750` v2, score 130.0, dist 0.0 m,
area 694.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 130.0 point-in-footprint + exact name, margin 112.1; 694.4m2, 22.4x32.8m rectangle fits tetrastyle front + deep courtroom block.
Anchor = footprint ring vertex-mean (-82.59464890, 32.17422305), never the NRHP point
(-82.59472251599999, 32.17428151400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -3°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Red/cream brick Doric tetrastyle front, projecting quoin pavilions, double-window tiers (round-arch centre upper), hipped roof, four-stage octagonal dome with clocks and lantern. Front = north short end, inferred text-only, flagged.

Heights eave 7.6 m / total 16.5 m from nomination stories/form
and photo proportion; Overture height 12.150632858276367 checked. Palette wall
[0.62, 0.38, 0.3, 1], roof [0.34, 0.36, 0.38, 1], accent [0.78, 0.7, 0.56, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Lowered hip roof and raised four-stage octagonal dome clear of it, deepened Doric tetrastyle portico with thicker columns/capitals, made front corner pavilions project further, and added cream-brick bands/quoins/dome stage against red wall (red-and-cream).
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/montgomery/80001122

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and text-only evidence (Photos PDF not digitized) from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: oversize hip roof swallows the base of the four-stage octagonal dome and the Doric tetrastyle front with projecting quoin pavilions is not legible; red-and-cream brick is a single wall colour
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only, labelled as such. Score 130 point-in-footprint+name, 694.4 m2 / 22.4x32.8 m fits tetrastyle front + deep block. Double-window tiers (stepped flat-arch below, round-arch centre above), hooded clocks and lantern present in kind; front=north short end inferred. Regression/detail: window regularity mostly held; dome/clock silhouette squat, quoins/pilasters weak.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: side elevations are sparse/irregular for the documented double-window tiers, and dome stages/hooded clocks remain small against the hipped roof sections
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Text-only (Photos PDF not digitized). Stage-5 lowered hip roof, raised four-stage octagonal dome/lantern clear of it, deepened Doric tetrastyle portico, projecting quoin pavilions and red-and-cream brick bands address the stage-3 discrepancy in kind. Footprint fits tetrastyle front + deep block; front orientation inferred. Regression/detail: window regularity only partly held; mean below pass bar.
