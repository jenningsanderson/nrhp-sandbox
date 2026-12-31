---
nrhp_ref: '78002664'
name: Heiner, Daniel, House
state: utah
county: morgan
city: Morgan
address: 543 N. 700 East
gers_id: 18b0fe45-951c-46e7-b0d6-fadded2a17de
overture_version: 5
status: finished
held_reason: null
lon: -111.67750625
lat: 41.0507706
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002664.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002664.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002664
anchor:
  lon: -111.67750625
  lat: 41.0507706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e3056c625ceb5bc03ab3b85a828644402f10a90e5eeb5bc00c97b0917f86444048e581235ceb5bc0f0e599f27c864440909a1b785aeb5bc01e02a2bb7f864440e3056c625ceb5bc03ab3b85a82864440
  bbox:
  - -111.6776158
  - 41.0506881
  - -111.6773968
  - 41.0508531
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
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002664 — Heiner, Daniel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Daniel Heiner House, five-over-five I-form central-hall house, two-story porch almost full facade width with columns matching five-part facade division, porch railings/balustrades, stucco walls originally scored as cut stone, painted slate blue, shingle roof (asphalt covered). Photo 1 viewed: 6 porch columns, centre door, 2 windows each side both floors, end chimneys, quoins.

## Match decision

Top candidate 18b0fe45 score 35.0, dist 5.0 m, 168 m2 rotated square trace (body+two-story porch), margin 10.1 over 303 m2 neighbour. Accepted; square trace is porch-inclusive.
Anchor = footprint ring vertex-mean (-111.67750625, 41.0507706),
never the NRHP point [-111.67747318199997, 41.050880333000066]. Footprint 168.0 m2,
dist 5.0 m, score 35.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.2 m. Eave 6.8 m / total 9.2 m from nomination description + photo proportion; Overture height 4.271670341491699 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Walls recoloured slate-blue scored stucco with quoin contrast; main shingle roof lightened and shallowed (ridge 8.7 m); distinct low porch roof separated below the main eave, upper columns shortened to meet it; five-over-five openings regularised as clean dark rectangles behind the six columns; railings/balustrades and end chimneys retained, chimneys seated on the lowered roof.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Daniel Heiner House (78002664)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 4/3/4/2/3 = 3.20
Verdict: HELD
Largest discrepancy: Closest of the tranche — five-bay I-form, two-story columned porch, railings, end chimneys and quoins read — but walls are tan instead of slate-blue scored stucco, the main roof is too dark/steep and swallows the porch roof, and upper openings are partly obscured/irregular.
footprintProblem: none

## Fix instructions

Recolour walls slate blue with scored-stone/quoins contrast and lighten/shallow the shingle roof; separate a distinct low porch roof below the main eave; regularise five-over-five openings (centre door, two windows each side, both floors) as clean rectangles behind the six columns; retain railings/balustrades and end chimneys.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Slate-blue five-over-five facade, six-column two-story porch, railings, quoins and end chimneys now match photo; remaining gap is main/porch roofs still heavy and upper openings partly shadowed by porch roof.
footprintProblem: none
Regression check: Improved vs stage-3 (slate blue, separated porch roof, regular dark openings); no regression in bay rhythm or silhouette.
