---
nrhp_ref: 85000805
name: Boulder Elementary School
state: utah
county: garfield
city: Boulder
address: Off UT 51
gers_id: f51c4b68-8fb0-4e1f-b7e6-11793db84b41
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.42370340833332
lat: 37.90888983333333
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000805
anchor:
  lon: -111.42370340833332
  lat: 37.90888983333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007ba8c87c1bdb5bc05ba1fe6959f44240afb552631ddb5bc0a99a6a7759f4424062d3ef671ddb5bc0c7e75fdc57f44240327ac95a1edb5bc0d9243fe257f44240d35a87591edb5bc0b562c96658f442403776e4a320db5bc0c19ab97658f44240909037af20db5bc00a59277854f44240f0e65f811edb5bc093e00d6954f4424091c71d801edb5bc0876066e954f442409240834d1ddb5bc0b7e402e154f44240507f07501ddb5bc0c3da73f453f44240bc804d8c1bdb5bc09f60b5e853f442407ba8c87c1bdb5bc05ba1fe6959f44240
  bbox:
  - -111.4238699
  - 37.9088107
  - -111.4235527
  - 37.9089803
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000805 — Boulder Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Boulder Elementary School (1935-36 PWA): one-story frame, hipped roof over rectangular plan, projecting gabled front porch with recessed entrance/flanking windows, long hipped rear extension, narrow 4-inch clapboards, plain cornice/frieze, cornice returns, pedimented doorway head, zig-zag belt course (Section 7; Photos pp.1-4 viewed).

## Match decision

Nearest f51c4b68 403 m2 at 12.6 m (<=25 m convergence; trace includes rear extension/porch); named 'Boulder Elementary' 888 m2 at 258.8 m rejected as modern school. Identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-111.42370340833332, 37.90888983333333), never the NRHP
point [-111.42344022199995, 37.90892170800004]. Footprint 402.7 m2, dist 12.6 m,
score 27.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.8 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

subdivided trace to school block + long hipped rear extension (wall proportion restored, roof no longer dominates); projecting gabled front porch with recessed entry/flanking windows replaces full-width shed porch, cornice returns, pedimented door head, zig-zag belt course, regular tall classroom windows.

## Judge reviews

# Judge — 85000805 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2.5/2/2.5/3.5/2 = 2.50
Verdict: HELD
footprintProblem: too-big

Largest discrepancy: 403 m2 trace makes a low, roof-dominated slab; projecting gabled front porch/recessed entry and long rear extension do not read at correct proportion.

Fix instructions: Subdivide trace to school + rear extension, raise wall proportion, add projecting gabled porch with flanking windows, cornice returns, pedimented door head and zig-zag belt course.

## Re-judge (stage 5)

Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 403 m2 trace (school+rear extension/porch) at 12.6 m is assumptive and oversize; identity not proven by cache, model subdivided within trace.
footprintProblem: too-big
Regression check: Classroom windows regular; gabled porch grounded; hipped roofs correct; rear extension silhouette reads, minor window bowties.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Porch/recessed entry, cornice returns, pedimented head, zig-zag belt and clapboard palette improved, but footprint fit <3, so HELD.
