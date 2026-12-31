---
nrhp_ref: 85001602
name: Spence, William, House
state: nevada
county: carson_city
city: Carson City
address: 308 S. Thompson St.
gers_id: dbd605d3-8df5-4f09-97e0-181aba7c86ac
overture_version: 2
status: finished
held_reason: null
lon: -119.77172999999999
lat: 39.162447
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001602
anchor:
  lon: -119.77172999999999
  lat: 39.162447
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000397ea83462f15dc00a67b796c9944340397ea83462f15dc04aeeb089cc944340902dcbd765f15dc04aeeb089cc944340902dcbd765f15dc00a67b796c9944340397ea83462f15dc00a67b796c9944340
  bbox:
  - -119.771841
  - 39.162402
  - -119.771619
  - 39.162492
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001602 — Spence, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

William Spence House, 308 S Thompson (1875). NPS Text Section 7 + Photos viewed. 2.5-story brick-veneer Greek Revival side-hall/Italianate, E-W longitudinal axis fronting Thompson (E gable-end entrance), granite foundation, gable roof ridge brick chimney corbelled cap, projecting eaves moulded cornice, two-bay-by-two-bay double pile, sandstone water table/lintels/sills consoles, 2/2 sash, blinds upper, E door three-panel arched light + flat door hood full cornice on elaborate consoles/turned finials, single-bay porch sawn balustrade, S bay of E elevation projecting wood bay four 1/1 sash. Rear barn separate, NOT modelled.

## Match decision

Assumptive flagged: top score 33.1, dist 6.9 m (<=25 m), margin 13.0. Footprint 192 m2, 19.2x9.9 m E-W. Accepted.
Anchor = footprint ring vertex-mean (-119.77172999999999, 39.162447),
never the NRHP point [-119.77153877699999, 39.16242850400005]. Footprint 191.8 m2,
dist 6.9 m, score 33.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Sandstone water table, lintels/sills/consoles on E door/bay/upper window, blinds (shutters) upper E, door hood full cornice on consoles with turned finials, porch columns + sawn balustrade, cornice brackets.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4 m / ridge 9.2 m 2.5-story photo proportion; Overture 4.93 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 85001602 Spence, William, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: E gable entrance bay/porch present but sandstone lintels/consoles, blinds and door hood finials simplified; long roof dominates 2x2 double pile.
footprintProblem: assumptive

## Assessment
2.5-story brick Greek Revival/Italianate, ridge chimney, projecting bay and porch read vs photo; 192 m2 assumptive.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Detail water table/lintels/sills, door hood consoles/finials and porch balustrade; verify footprint.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Sandstone water table, lintels/sills/consoles on E door/bay/upper window, blinds (shutters) upper E, door hood full cornice on consoles with turned finials, porch columns + sawn balustrade, cornice brackets.
Regression/detail check vs stage-3 render: openings remain regular
rectangles/arches in documented bay rhythm, no overlapping irregular
windows added; silhouette features checked against Section 7/photos
above; complexity added only where judge fix instructions/evidence
call for it. Candidate = rounds/stage-5.gltf, pending independent
re-judge; no new scores claimed.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Sandstone water table/lintels/consoles, blinds, door-hood finials and porch balustrade now present; largest remaining discrepancy is the long roof dominating the 2x2 double pile and brick reading tan; assumptive 6.9 m match.
footprintProblem: assumptive

Assessment: 2.5-story brick Greek Revival/Italianate, ridge chimney, projecting bay and E gable entrance read vs photo; 192 m2. Meets pass bar.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
