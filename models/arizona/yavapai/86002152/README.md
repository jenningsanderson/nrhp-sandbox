---
nrhp_ref: '86002152'
name: Master Mechanic's House
state: arizona
county: yavapai
city: Cottonwood
address: 333 S. Willard St.
gers_id: 45d58098-f6d1-4eb2-a6d6-5125b1d1b3ed
overture_version: 2
status: finished
held_reason: null
lon: -112.02664361
lat: 34.73335222
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002152
sculpt: sculpt.py
anchor:
  lon: -112.02664361
  lat: 34.73335222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000057934cf3b3015cc03ae3a029e05d41407f51ddb7b5015cc0a523ca28e05d4140b5f171b7b5015cc09af1118cde5d414003339534b5015cc09af1118cde5d414026ad5340b5015cc04122122add5d41409149a187b5015cc04122122add5d41409149a187b5015cc0efe1372adc5d4140bcebc781b2015cc01861e52bdc5d4140874b3382b2015cc082f1c28cdf5d414057934cf3b3015cc0ed31ec8bdf5d414057934cf3b3015cc03ae3a029e05d4140
  bbox:
  - -112.0267162
  - 34.7332814
  - -112.0265202
  - 34.7334034
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002152 — Master Mechanic's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity confident-ish 5.6m; footprint none, irregular outline.

## Evidence (Section 7 read; Photos PDF viewed)

Master Mechanic's House, Craftsman Bungalow 1.5 stories 40x45ft, brick, gabled hip roof rolled asphalt, shed dormer with lights/vent, exposed rafters/brackets, 2/2+1/1 wood windows, off-center entry + second entry, recessed open porch brick piers, one exposed + one internal chimney. Front photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `45d58098-f6d1-4eb2-a6d6-5125b1d1b3ed` v2, score 34.4, dist 5.6 m,
area 208.5 m², sources Esri Community Maps, Microsoft ML Buildings. score34.4 dist5.6m, 208.5m2 irregular.
Identity: identity confident-ish: score34.4 dist5.6m margin5.8; irregular footprint.
Anchor = footprint ring vertex-mean (-112.02664361, 34.73335222), never the NRHP point [-112.02659285799996, 34.73323068900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0.1°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.55, 0.32, 0.24, 1] / roof [0.34, 0.3, 0.28, 1] / accent [0.9, 0.84, 0.72, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 4.4 m / total 7.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): wide explicit shed dormer proud of south eave with four lights and vent disc, replacing triangular gable dormer.

## Judge reviews

# Independent judge — 86002152 Master Mechanic's House

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: shed dormer reads as a small triangular gable rather than a wide shed dormer with lights/vent
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Craftsman bungalow hip-roof mass, recessed porch on brick piers, off-centre/second entries, regular windows, exposed-rafter brackets and two chimneys match text/photo; footprint score 34.4 at 5.6 m, irregular outline. Gabled-hip nuance and brick/rolled-asphalt palette are plausible but dormer form is the weak silhouette detail.

Regression/detail check: Stage1->3 adds chimneys/brackets/rail; windows stay regular. Dormer silhouette is the regression/detail item; no invented signage.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: gabled-hip nuance and brick/rolled-asphalt material legibility remain simplified in the tan/texture-blind render
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Wide explicit shed dormer proud of the south eave with four lights and vent disc replaces the stage-3 triangular gable dormer; Craftsman hip mass, recessed porch on brick piers, off-centre/second entries, regular windows, exposed-rafter brackets and two chimneys match Section 7/photo. Brick palette from README. Footprint score 34.4 at 5.6 m, irregular outline.

Regression/detail check: Dormer silhouette regression fixed with documented form; windows regular, chimneys/brackets evidenced, no invented signage. No complexity without evidence vs stage-3.
