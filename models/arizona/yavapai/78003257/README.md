---
nrhp_ref: '78003257'
name: Wells House
state: arizona
county: yavapai
city: Prescott
address: 303 S. Cortez
gers_id: c162a7a4-754b-40aa-88ff-f6334a4d94b3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4684347
lat: 34.53772629
eave_height_m: 6.2
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003257
sculpt: sculpt.py
anchor:
  lon: -112.4684347
  lat: 34.53772629
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000021ec6f64f91d5cc08ca438a2d64441401a0923acfc1d5cc02769fe98d6444140c60ac8a8fc1d5cc04c930843d34441404fda6509fc1d5cc07612b644d3444140bb1a8f08fc1d5cc0a682e563d244414074a213f8f91d5cc02300ee68d24441400962eaf8f91d5cc0e785e05dd3444140ceed1461f91d5cc011058e5fd344414021ec6f64f91d5cc08ca438a2d6444140
  bbox:
  - -112.4685469
  - 34.5376706
  - -112.4683459
  - 34.5378001
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003257 — Wells House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity assumptive nearest 18.5m; footprint 240m2 too-big incl porch/additions.

## Evidence (Section 7 read; Photos PDF viewed)

1878-79 Victorian Italianate 2-story wood frame, symmetrical plan/front, clapboard, shingle roof with intersecting ridges, decorative gable tie beams, tall windows/central mass, pair of corbeled chimneys, porch modified c.1890. Front photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `c162a7a4-754b-40aa-88ff-f6334a4d94b3` v2, score 21.5, dist 18.5 m,
area 240.1 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 18.5m score21.5, margin 12.0; 240m2 irregular plan fits house+porch/additions.
Identity: identity_held: assumptive nearest <=25m on S. Cortez; footprint includes porch/addition mass.
Anchor = footprint ring vertex-mean (-112.4684347, 34.53772629), never the NRHP point [-112.46870054799996, 34.537907666000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.92, 0.9, 0.85, 1] / roof [0.34, 0.3, 0.27, 1] / accent [0.2, 0.24, 0.22, 1], texture clapboard, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 6.2 m / total 8.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): compact symmetrical mass centred in elongated footprint, central front gable with tie/king-post/diagonal braces, Italianate hoods/cornice, symmetrical porch and chimney pair.

## Judge reviews

# Independent judge — 78003257 Wells House

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: elongated oversize mass (240 m2 footprint incl. porch/additions) contradicts the essentially symmetrical, compact two-storey front in text/photo
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Pair of chimneys, intersecting-ridge intent, east porch with columns/rail and tall regular windows are present. Render is dominated by one long main gable plus secondary blocks; decorative gable tie beams are only a trim box, central-mass verticality and Italianate window mouldings are weak, and visible openings are sparse. Clapboard/shingle palette plausible; identity assumptive at 18.5 m.

Regression/detail check: Stage1->3 adds chimneys/porch rail/openings regularly; no over-complication, but added blocks increase elongation. Check tie-beam silhouette and chimney corbelling in fix round.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 240 m2 elongated assumptive footprint (18.5 m, porch/additions) still unverified, and visible openings are sparse for the symmetrical Italianate front
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Compact symmetrical mass centred in the footprint, central gable tie/king-post/braces, Italianate hoods/cornice, porch and chimney pair address the stage-3 elongation and match Section 7/photo in kind. Chimneys read heavy/dark and tie-beam detail is weak in the isometric view. Clapboard/shingle palette plausible from README.

Regression/detail check: No regression: elongation reduced (20.8x14.8 m to 14.0x10.7 m bbox), windows regular, chimney pair documented. Silhouette detail (tie beams/corbelling) improved but not fully legible; footprint caps score.
