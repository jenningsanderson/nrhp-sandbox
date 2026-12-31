---
nrhp_ref: 09000246
name: Dowdy, George O., Rental Cottage
state: arizona
county: maricopa
city: Glendale
address: 6818 N. 60th Ave.
gers_id: a474d311-394b-47d6-ac8d-04ac0884e5eb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.189576
lat: 33.53756911
eave_height_m: 2.9
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000246
sculpt: sculpt.py
anchor:
  lon: -112.189576
  lat: 33.53756911
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c5724bab210c5cc0724d81cccec4404043aed4b3200c5cc0a2d11dc4cec44040723271ab200c5cc095ef1989d0c4404077a1b94e230c5cc036e7e099d0c44040471d1d57230c5cc0134548ddcec44040d7c39789220c5cc043c9e4d4cec44040bf81c98d220c5cc0cc988235cec44040c5724bab210c5cc0fc1c1f2dcec44040c5724bab210c5cc0724d81cccec44040
  bbox:
  - -112.189657
  - 33.537542
  - -112.189494
  - 33.537616
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000246 — Dowdy, George O., Rental Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

1932 cobblestone rental cottage, National Folk gable-front-and-wing, L-shaped ~24ft wide x 28ft deep plus 14ft rear addition, low-pitched gable metal roof, river cobble walls in rough coursing with larger shiner stones, front porch and rear room additions. Text read; Photos PDF not digitized.

## Match decision

Chosen GERS `a474d311-394b-47d6-ac8d-04ac0884e5eb` v1, score 29.3, dist 10.7 m,
area 98.9 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate -60.7.
REJECT point-in 442.4m2 merged row; chosen candidate1 area98.9m2 dist10.7m north toward documented north property line, size fits 24x42ft L cottage. identity_held reassignment.
Anchor = footprint ring vertex-mean (-112.18957600, 33.53756911), never the NRHP point
(-112.18954996299999, 33.53744529100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): cobblestone coursing made legible with regular stone-tone course bands on both ranges, corner piers, and staggered shiner-stone panels on front/south faces. Reassigned-identity cap unchanged.

Palette wall [0.55, 0.52, 0.48] / roof [0.45, 0.47, 0.48] / dark glass [0.08, 0.11, 0.15],
texture stone. Heights eave 2.9 m / total 4.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09000246 Dowdy, George O., Rental Cottage (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF not digitized, text-only judgement. Identity held: reassigned from merged row.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Reassigned identity (rejected point-in merged row for the north cottage) caps footprint fit, and cobblestone coursing/shiner stones are texture-only with no modelled relief
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

Gable-front-and-wing L cottage, low-pitched metal gable roofs, attached front porch on posts, regular openings and modelled area matching the 98.9 m2 footprint all fit the National Folk description. Stone TEXTURE with gray palette and gray metal roof is correct in the candidate; renderer ignores the stone texture so walls read flat gray. Rear addition is merged into the wing rather than separately expressed.

## Regression + detail check

Regression/detail: porch attached and roofed, openings regular/on-plane, no bowtie or unevidenced features. Plan proportions are rotated relative to the documented 24x42 ft description, a secondary discrepancy. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.0/3.0/3.0 = 3.20
Verdict: HELD
Largest discrepancy: Reassigned identity caps footprint fit, and cobble coursing reads as regular horizontal log-like stripes rather than rough river-cobble coursing with shiner stones
footprintProblem: none

Critique + regression: Gable-front-and-wing L cottage, low-pitched metal gables, attached front porch on posts and regular openings remain correct; stage-5 course bands/shiner panels are present on both ranges but in render they are overly regular stripes that fight the documented rough coursing, so features/materials do not rise above 3.0 (stone texture renderer-ignored, gray palette/metal roof otherwise right). Regression: added relief complexity without convincing cobble legibility vs the plainer stage 3; no floating openings. Reassignment from merged row caps footprint at 3.
