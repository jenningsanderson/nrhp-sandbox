---
nrhp_ref: '06000710'
status: finished
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---
# Schick--Ostolasa Farmstead (06000710)

Address: 5213 Dry Creek Rd., Ada County, Idaho.

Status: held, stage-5 fix built, awaiting independent re-judge. Final mean unknown.

footprintProblem: one-of-several

## Evidence
Farmstead of seven contributing buildings; farmhouse modelled as principal building. c.1864 one-storey prove-up shack 16x21.5 ft, clapboard, 4/4 sash; c.1870s two-storey south addition 16.5x27 ft with central brick chimney through ridge; c.1940s one-storey north kitchen 12.4x16.4 ft; wood-shingle roofs; west open porch on four posts with brackets and lattice skirt.

## Match reasoning
Candidate 0 is 2.3 m from the point, 136.1 m2; all other candidates are >440 m away. Its diagonal long axis matches the accreted farmhouse in photos. Outbuildings are not modelled, hence one-of-several. Matched GERS 9bdf726b-cf13-4fe9-bf92-b120cdb8a13f (Overture 2026-12-16.0, version 2), candidate distance 2.3 m, area 136.1 m2. Anchor is the footprint ring vertex-mean (-116.248950, 43.723019), never the NRHP point.

## Gaps / uncertainties
Component lengths compressed to fit the diagonal outline; outbuildings omitted.

## Sources
NRHP nomination Text and Photos PDFs (NPS); Overture footprint from idaho-matches.json. No Mapillary imagery used.

## Stage-5 fix (2026-12-31)
Documented component lengths restored (27ft two-storey lowered to 5.6m eave, 21.5ft shack, 16.4ft kitchen); gable-end and south windows; porch brackets and lattice skirt. Judge stage-3 3/3/3/4/3=3.2 one-of-several. Openings rebuilt proud of exterior with explicit normals and pale frames/dark sash; porches open-column (no solid blocks); plinth (where present) 0.35m quiet panelized ground slab, no cream trim; geometry panelized <=1.25m; flat roofs dark and below parapets. Saved as rounds/stage-5.gltf (no stage-4). Evidence: nomination Section 7/photos in cache-tranche2-28, read/viewed for this fix. No Mapillary imagery used.

## Judge reviews

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Accreted component proportions are compressed and the two-storey block reads too tall and narrow against the farmhouse photos.
footprintProblem: one-of-several
Three accreted masses, west porch, central chimney and clapboard are present, and the farmhouse is correctly the principal building of seven. Blank gable ends, simplified porch brackets/lattice and compressed lengths keep every category at or near the minimum, below pass standard.

## Re-judge (stage-5)
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: two-storey block remains tall and narrow and the dark diagonal plinth slab dominates the SE iso
footprintProblem: one-of-several
Candidate verified identical to stage-5 and rendered z-buffered/texture-aware in six views. Three accreted masses, central chimney, clapboard, gable-end and side windows, and the open west porch with columns, brackets and lattice skirt now read against the farmstead photos. Component proportions are improved but the two-storey section is still high, openings are a regular invented grid, and six contributing outbuildings remain unmodelled; one-of-several is not a cap, but the mean stays below pass.

## Final re-judge (stage-6)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: West porch lattice skirt and brackets are token, and east/kitchen fenestration is an invented grid rather than the documented single centred kitchen sash.
footprintProblem: one-of-several

Stage-6 verified: candidate.gltf is byte-identical to rounds/stage-6.gltf (sha256 bd497d46...). Z-buffered, texture-sampling renders (front/back/ends/plan/three isos, scratch cache-tranche2-28/rejudge-ada28/06000710-z.png) show three accreted masses in the documented order and proportions -- c.1940s one-storey kitchen, c.1864 one-storey prove-up shack, lowered/widened c.1870s two-storey south addition (eave 5.0 m, ridge 6.75 m, total 7.45 m with chimney) -- with central brick chimney through the ridge, elevated bracket-supported chimney, white clapboard texture (average 0.910/0.894/0.857 under white/default factor), brown wood-shingle roofs, corner boards, smaller upper 4/4 sash with cross divisions, transomed doors, and the open west porch on posts with bracket shapes. The plinth is now a quiet inset slab rather than the dark dominating stage-5 slab; bbox 17.40x18.80 m on the diagonal axis.

Features and footprint fit stay 3: hearts-and-diamonds lattice is only a token dotted skirt, segmental-arch south wall dormers and pedimented first-floor heads are not distinguished, east-side and kitchen windows are invented in a regular grid, and the inset slab still extends beyond the house on one side in plan/iso. Six contributing outbuildings are unmodelled, hence one-of-several, which is not a cap. No category is below 3 and footprint fit is 3, so the recognisable farmhouse passes.
