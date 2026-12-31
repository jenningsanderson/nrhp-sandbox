---
nrhp_ref: '82002342'
name: George Evans House
state: delaware
county: new_castle
city: Newark
address: 5 W. Main St.
gers_id: 0c7f94bb-6282-4116-be46-2f8cf389e28f
overture_version: 2
status: finished
lon: -75.75395478888889
lat: 39.68275953333333
eave_height_m: 6.9
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002342
anchor:
  lon: -75.75395478888889
  lat: 39.68275953333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003f575bb13ff052c0200890a163d743407a13e8b83ff052c0668e401768d74340f0b03f3f42f052c05451611168d743408570164042f052c03dd34b8c65d74340970cb6c741f052c055151a8865d7434044f751b241f052c0cee15aed61d743404aeb6f0940f052c063a131ee61d74340154bdb0940f052c062c90b9f63d743403f575bb13ff052c0200890a163d74340
  bbox:
  - -75.7540436
  - 39.682676
  - -75.7538875
  - 39.6828641
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002342 — George Evans House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Evidence

Evidence: NPS Text Sec.7 + Photos 49-50 viewed. 2.5-story brick, stone foundation, T plan, cross-
gable roof, three bays north main facade, 2/2 sash 1st+2nd floors, circular-arched windows at cross-
gable ends, raised-panel door + transom, single-bay portico fluted Doric columns/flat pilasters/deep
molded cornice/flat roof, SE 1-story porch wrought-iron balustrade, deep boxed cornice with brackets
+ molded returns, centre cross gable, 1.5-story brick kitchen wing rear with frame porch west.
MATCH: top candidate chosen, 'George Evans House', point-in-footprint, score 106.7, dist 0, 235.8
m2. Identity confident. Anchor unverified.

## Match decision

Top candidate chosen: 0c7f94bb 'George Evans House' v2, score 106.7, dist 0, 235.8 m2, point-in-footprint.
NRHP point [-75.75390010299998, 39.68278048800005] (never the anchor). Anchor = primary footprint
ring vertex-mean (-75.75395478888889, 39.68275953333333), unverified.
Footprint problem: T-plan footprint clean; SE porch in footprint notch.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.9 m, total 10.0 m. Eave 6.9 m (2.5 stories), cross-gable ridge 10.0 m from Photos 49-50; Overture height 4.29 m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments.

## Uncertainties

- T-plan footprint clean; SE porch in footprint notch.
- Heights are photo-proportion estimates; Overture height (where present)
  is recorded in the match evidence and not used as total height.
- Pending independent judge; status held, quality not yet scored.

## Judge reviews

# Judge review — 82002342 George Evans House (NJ20, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: The 1.5-story rear kitchen wing renders nearly as dominant as the main block, and its side elevations are sparse, weakening the T-plan hierarchy seen in Photos 49-50.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — top candidate 0c7f94bb 'George Evans House', point-in-footprint, 5 W. Main St., 235.8 m2, clean T footprint.

Justification: NPS Text Sec.7 + Photos 49-50 (cache-NC18) viewed; candidate rendered to judge-scratch-NJ20/82002342-render.png and viewed. Massing 3.5: 2.5-story main block, centre cross gable and rear kitchen wing give correct cross-gable T form; kitchen ridge/eave proportions are heavy. Openings 3.5: regular three-bay north facade, 2/2 sash both floors, circular-arched cross-gable/gable-end windows and raised-panel door present; kitchen-wing windows sparse. Features 3.5: single-bay Doric portico, SE porch with rail, west frame porch, boxed cornice with brackets, shutters and three chimneys all present; portico/porch detail crude. Materials 3.5: brick wall texture averages ~(0.55,0.37,0.28), matching WALL (0.58,0.38,0.30) (textured, baseColorFactor null); roof (0.32,0.32,0.35), dark accent shutters correct, cream trim/plinth too pale for stone foundation. Footprint 4.0: clean T outline fit, SE porch correctly placed in footprint notch.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
