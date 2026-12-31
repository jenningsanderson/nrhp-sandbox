---
nrhp_ref: '86002149'
name: Clemenceau Public School
state: arizona
county: yavapai
city: Cottonwood
address: 1 N. Willard St.
gers_id: cca5e539-d800-448e-9546-441c206f7a9f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.02663093
lat: 34.74021554
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002149
sculpt: sculpt.py
anchor:
  lon: -112.02663093
  lat: 34.74021554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002a3009bcb8015cc00b2b700dc75e4140f46f97fdba015cc07ef2c17cc35e4140db4fc6f8b0015cc0517d8c5eb25e414047b0ccb6ae015cc0737511f0b55e4140c235d2adb2015cc02e54feb5bc5e4140f31e679ab0015cc02771b1fdbf5e4140e09398b1b2015cc0dd280d90c35e4140afaa03c5b4015cc0e50b5a48c05e41402a3009bcb8015cc00b2b700dc75e4140
  bbox:
  - -112.027038
  - 34.7398184
  - -112.0262887
  - 34.7404496
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002149 — Clemenceau Public School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity confident point-in; complex T footprint.

## Evidence (Section 7 read; Photos PDF viewed)

1924 Clemenceau Public School, Spanish Colonial Revival, 1&2 stories 200x100ft, flat roof single chimney, parapet with cap/tile cornice projection, grouped metal casements, 4 main entry doors off-center, open porch arcade of 7 piers with terra-cotta trim, brick-concrete, terracotta emblem/date/name. Arcade photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `cca5e539-d800-448e-9546-441c206f7a9f` v3, score 90.0, dist 0.0 m,
area 1669.7 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in, 1669.7m2 T plan.
Identity: identity confident: point-in-footprint.
Anchor = footprint ring vertex-mean (-112.02663093, 34.74021554), never the NRHP point [-112.02656837699999, 34.74008408900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at -45.9°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.58, 0.34, 0.26, 1] / roof [0.45, 0.3, 0.22, 1] / accent [0.88, 0.78, 0.64, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 7.6 m / total 8.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): 1-storey wings (single grouped-casement row) vs 2-storey centre, deep 7-pier arcade with arches between piers, grouped casements upstairs, pale flat roofs with terra-cotta parapet bands.

## Judge reviews

# Independent judge — 86002149 Clemenceau Public School

Scores: 3/2.5/3/3/4 = 3.10
Verdict: HELD
Largest discrepancy: generic two-storey window grid is applied across the 1-and-2-storey T-plan mass, so the arcade front and storey variation do not read
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Flat roofs/parapet bands, seven-pier open porch arcade, four entry doors, arched openings, single chimney and emblem/date/name band are present; footprint point-in (1669.7 m2). Front doors/arches/windows stack generically, grouped metal casements and terra-cotta trim/emblem are not legible, and brown flat roof slabs dominate render. Brick-concrete palette plausible.

Regression/detail check: Stage1->3 adds chimney/bands/emblem band; dense regular grid is over-complication without bay evidence. Silhouette: no invented tower; fix storey/bay rhythm and arcade depth.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: complex T footprint at 200x100 ft scale (incl. later/modern mass) and the seven-pier arcade front does not read clearly in the isometric render
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: One-storey wings with single grouped-casement row vs two-storey centre, deep seven-pier arcade with arches, grouped upstairs casements, pale flat roofs and terra-cotta parapet bands address the stage-3 generic grid and match Section 7/arcade photo in kind. Brick-concrete/terra-cotta palette from README. Identity point-in, but footprint complexity caps fit at 3.

Regression/detail check: No regression: generic two-storey grid reduced, casements grouped/regular, single chimney documented, no invented tower. Arcade depth/emblem detail remains weak; complexity is footprint-led, not decorative over-complication.
