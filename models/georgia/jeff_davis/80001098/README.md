---
nrhp_ref: '80001098'
name: Jeff Davis County Courthouse
state: georgia
county: jeff_davis
city: Hazelhurst
address: Courthouse Sq.
gers_id: 2cb67d60-81d6-44a0-b19a-b210ae139539
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.6006145
lat: 31.86255667
eave_height_m: 7.2
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001098
sculpt: sculpt.py
anchor:
  lon: -82.6006145
  lat: 31.86255667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000664f029b73a654c06f66f4a3e1dc3f403a2009fb76a654c0c8940f41d5dc3f409198a0866fa654c0c95a43a9bddc3f400a65e1eb6ba654c0f7c77bd5cadc3f40a437dc476ea654c0e8154f3dd2dc3f406edc627e6ea654c05f7afb73d1dc3f40664f029b73a654c06f66f4a3e1dc3f40
  bbox:
  - -82.601012
  - 31.862269
  - -82.600337
  - 31.862818
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001098 — Jeff Davis County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text PDF only; Photos PDF not digitized (placeholder))

1906 Neo-Classical courthouse (W. Chamberlin), stucco over cement block, unusual plan: octagonal pavilions on each corner of rectangular design, double arches mark entry, eastern-feeling central dome (dome windows enclosed in 1975 renovation), non-historic office building also on property. Photos PDF not digitized - text only.

## Match decision

Chosen GERS `2cb67d60-81d6-44a0-b19a-b210ae139539` v2, score 90.0, dist 0.0 m,
area 1708.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, margin 81.2; 1708.3m2, 32.7x59.5m - long merged rectangle likely courthouse + attached office mass; modelled whole footprint with dome over northern/central block, flagged merged/complex.
Anchor = footprint ring vertex-mean (-82.60061450, 31.86255667), never the NRHP point
(-82.60066541599997, 31.862678661000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 45°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Stucco rectangular block with octagonal corner pavilions/conical caps, double-arch entry, central dome on enclosed drum. Front orientation (+v NW) and dome position inferred text-only, flagged; long footprint may include office annex.

Heights eave 7.2 m / total 13.5 m from nomination stories/form
and photo proportion; Overture height 7.314382076263428 checked. Palette wall
[0.82, 0.78, 0.7, 1], roof [0.38, 0.4, 0.42, 1], accent [0.24, 0.26, 0.28, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Modelled only the northern ~31x31 m courthouse block of the merged 32.7x59.5 m footprint (southern attached office mass omitted), centred the eastern dome on that block with legible enclosed drum windows, and enlarged octagonal corner pavilions so they project in plan with taller caps. Too-big merged footprint flag remains.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/jeff_davis/80001098

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and text-only evidence (Photos PDF not digitized) from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: whole 32.7x59.5 m merged long footprint is modelled as one block, so the central dome sits off-centre over the northern block and octagonal corner pavilions read only as small roof caps, not corner pavilions in plan
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: text-only, labelled as such. Stucco palette, double-arch entry in kind and eastern-feeling dome present, but dome drum/windows enclosed, entry arches and pavilion massing are not legible against the giant hip roof. Score 90 point-in-footprint, 1708.3 m2 likely courthouse+attached office mass. Regression/detail: generic arch windows regular; dome/pavilion silhouette wrong in proportion, front orientation inferred.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: octagonal corner pavilions now project but are oversized tower-like masses, and visible elevations are largely blank — double-arch entry and window rhythm do not read against the giant hip roof
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Text-only (Photos PDF not digitized). Stage-5 modelling only the northern ~31x31 m block centres the eastern dome with enclosed drum windows, a real improvement over stage 3, but pavilion proportion and openings remain weak. Merged 1708.3 m2 footprint includes attached office mass. Regression/detail: dome silhouette centred; pavilion caps overscaled, front orientation inferred.
