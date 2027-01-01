---
nrhp_ref: 03000591
name: Pace House
state: georgia
county: jeff_davis
city: Hazlehurst
address: 61 E. Coffee St.
gers_id: 7eea8eb1-5009-4626-96a4-25fd8565ffd8
overture_version: 2
status: finished
held_reason: null
lon: -82.5962894
lat: 31.8678353
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000591
sculpt: sculpt.py
anchor:
  lon: -82.5962894
  lat: 31.8678353
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000448f73f629a654c0344dd87e32de3f4084ebf6fe2ba654c0319413ed2ade3f40866a943f29a654c0bf53b76922de3f40450e113727a654c0c10c7cfb29de3f40448f73f629a654c0344dd87e32de3f40
  bbox:
  - -82.5964353
  - 31.8677126
  - -82.5961435
  - 31.867958
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fe2303c2-e522-4ce7-9a6d-01b1a276a40a
  judge_agent: f566b2a0-7fb2-4759-91ef-fd833796fd4a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000591 — Pace House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge. No final scores claimed.

## Evidence (NPS Text+Photos PDFs viewed (Photo 1 NW front))

c.1900 one-story gabled-ell cottage, minimal Folk Victorian, cross-gabled asphalt roof, two interior brick chimneys, painted pine novelty siding, diamond gable vents, brick-pier foundation with lattice, 2/2 windows, shed-roof front and rear porches on paired turned posts with spindle balustrades/jigsaw brackets, front/rear doors with 3-pane sidelights+transom; gabled front at NE end, recessed wing with entry, extra broad rear gable room. Photo 1 viewed (NW front). Contributing storage building not modelled.

## Match decision

Chosen GERS `7eea8eb1-5009-4626-96a4-25fd8565ffd8` v2, score 90.0, dist 0.0 m,
area 370.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 90.0 point-in-footprint, margin 65.2; 370.9m2, 18.4x22.0m rectangle at 61 E Coffee St, named Hazlehurst Museum Society (museum use) - identity strong.
Anchor = footprint ring vertex-mean (-82.59628940, 31.86783530), never the NRHP point
(-82.59626070899998, 31.86774962000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 45°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dome, signs as documented;
   lettering not modelled.

Gabled-ell cottage: NE front gable with diamond vent, recessed wing entry under shed porch with paired posts/spindle rail, cross-gabled asphalt roofs, two brick chimneys, lattice foundation. Diamond vent approximated as disc, flagged.

Heights eave 3.5 m / total 6.4 m from nomination stories/form
and photo proportion; Overture height 5.557650566101074 checked. Palette wall
[0.86, 0.83, 0.74, 1], roof [0.3, 0.29, 0.29, 1], accent [0.2, 0.22, 0.2, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used.

## Stage 5 fix (f-ga4, addressing judge largest discrepancy)

Pulled rear shed porch inside the rectangular footprint with deck/rail, and replaced disc vent approximation with a diamond-reading crossed vent. Unseen elevations remain inferred rhythm.
Regression check vs stage-3: regular window/bay rhythm retained, no complexity added without nomination/photo evidence; identity/footprint flags in JUDGE.md unchanged where geometry cannot resolve them.

## Judge reviews

# Judge review — georgia/jeff_davis/03000591

Independent judge agent: j-ga4 (session f566b2a0-7fb2-4759-91ef-fd833796fd4a), separate from sculptor. LOCAL ONLY.
Method: read nomination Section 7/description and photo 1 NW front viewed from cache-ga4, rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: rear shed porch extends beyond the rectangular footprint and diamond gable vent is approximated as a disc; unseen elevations follow inferred rhythm
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photo 1. One-story gabled-ell/cross-gabled form, NE front gable, recessed entry wing, shed front/rear porches on paired turned posts with spindle rail, two interior brick chimneys, lattice pier foundation and painted novelty siding all read. Match score 90 point-in-footprint, 370.9 m2, named museum use; footprint is a plain rectangle for an ell plan, hence fit 3. Regression/detail: 2/2 window rhythm regular; jigsaw brackets/sidelights weak but no complexity without evidence.

## Re-judge (rj-ga4, separate agent, LOCAL ONLY)

Independent re-judge agent: rj-ga4 (session 734c0290-4534-4f0a-93ec-2e0e5a14a9b7), separate from sculptor, stage-4 judge and stage-5 fixer. Method: re-read nomination Section 7/description from cache-ga4 and viewed exterior photos where digitized (text-only labelled where Photos PDF is a placeholder), rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) with pipeline/render_gltf_png.py and compared vs evidence and stage 3; materials judged from sculpt palette/spec as wall texture renders beige in that renderer. No sculpt.py edits.

Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: plain rectangular footprint (370.9 m2) only approximates the gabled-ell plan, and unseen elevations follow inferred rhythm
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

One-story cross-gabled ell, NE front gable, recessed entry, shed porches on paired posts with spindle rail, two interior brick chimneys, lattice piers and novelty siding match Section 7/photo 1; stage-5 rear porch now inside footprint and diamond gable vent reads as diamond. Regression/detail: 2/2 window rhythm regular, no complexity without evidence.
