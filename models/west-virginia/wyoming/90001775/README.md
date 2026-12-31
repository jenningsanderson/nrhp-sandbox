---
nrhp_ref: '90001775'
name: Itmann Company Store and Office
state: west-virginia
county: wyoming
city: Itmann
address: WV 10/16
gers_id: 3b28e9a8-2744-4fc2-84b3-7cc038e26e50
overture_version: 1
status: finished
held_reason: null
lon: -81.41745905
lat: 37.57396845
eave_height_m: 8.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001775
anchor:
  lon: -81.41745905
  lat: 37.57396845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008f68a78bb95a54c0cc0fb79e7cc94240829dac62bb5a54c026c808a870c942407eb89a2bb95a54c0d3b540cc6fc9424007fb65e6b85a54c073d5e18d71c9424044392c68b55a54c055c26e3370c94240bcb77deab35a54c0ebec1ae379c9424062dc0da2b55a54c05c188e8c7ac942409dc94807b55a54c00722307b7ec942405a6f8a7db85a54c03c7771d17fc94240602cc203b95a54c0c0a9b46a7cc942408f68a78bb95a54c0cc0fb79e7cc94240
  bbox:
  - -81.4176871
  - 37.5737243
  - -81.4172312
  - 37.5742132
publishable: true
footprint_problem: courtyard-included-in-polygon
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 90001775 — Itmann Company Store and Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).
Render in `render.png`.
Stage 5 fix round (WV3b HELD): full stepped parapet gable walls across A/C fronts replacing post-like piers, C lengthened c.6 m relative to A; corner wing with rounded-arch windows in blind arches, true lunettes, centre-door fanlight/pediment/pilasters, industrial projecting sash; loggia seated on piers with parapet/half-gable roof, courtyard/rear loading docks and C courtyard dormer added. `rounds/stage-5.gltf` = `candidate.gltf`, pending re-judge.

## Evidence

1923-25 Itmann Company Store and Office: rough-faced native sandstone Classical Revival, open courtyard plan of four sections - A (north) and C (south, ~20 ft longer) are 2.5-story parapeted gable-front blocks, B is 1-story flat-roofed rear section, D is 1-story parapeted half-gable loggia linking A/C at front over driveway arch; A 3-bay front/5-bay sides with lunettes in gable ends and three front doors (centre fanlight/pediment), C 3-bay gable end/7-bay sides with 3-section storefront, 1-story corner wing with rounded-arch windows in blind arches, industrial projecting windows, ceramic tile roof. Photos viewed: stone gable block with boarded windows, loggia arches, stepped parapet storefront gable.

## Match decision

Top candidate score 90, point-in-footprint, 1406 m2, margin 90. Identity verified vs WV10/16 Itmann address and courtyard complex extent; footprint is the outer boundary including courtyard/loggia as solid - courtyard carved in model between sections, flagged merged-courtyard. No adjacent building merged.
Anchor = footprint ring vertex-mean (-81.41745905, 37.57396845),
never the NRHP point [-81.41758023699998, 37.57394702800008]. Footprint 1406.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Second candidate: b2cb9a87 score 0.0 area 24.8 name None.
Confidence: high identity, medium courtyard plan. Footprint problem: courtyard included in footprint polygon.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.4 m, total 12.4 m. Eave 8.4 m / total 12.4 m (parapeted gables) from 2.5 stories in Section 7/photos; loggia/B 4.6 m. No Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# JUDGE — 90001775 Itmann Company Store and Office

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-wv3 (1923-25 rough-faced native sandstone Classical Revival, open courtyard plan of four sections: A north and C south, C c.20 ft longer, both 2.5-story parapeted gable-front blocks, B 1-story flat-roofed rear section, D 1-story parapeted half-gable loggia linking A/C at front over driveway arch; A 3-bay front/5-bay sides, lunettes in gable ends, three front doors with centre fanlight/pediment; C 3-bay gable end/7-bay sides, three-section storefront, 1-story corner wing with rounded-arch windows in blind arches, industrial projecting windows, ceramic tile roof, loading docks, courtyard chimney/dormer); photos 90001775-01/-03; render.png and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Courtyard plan with two gable-front blocks, rear B section and front loggia is legible and correctly carved from the outer footprint; A/C are near-equal (C only c.3 m longer, not c.20 ft), gable roofs are fully exposed where photos show parapeted gable fronts, and the loggia roof floats as a thin slab. |
| Openings/bays | 3.0 | A 5-bay and C 7-bay sides, 3-bay fronts, storefront and loggia arches present; openings are uniform dark rectangles both floors, lunettes are plain arches, corner-wing rounded-arch/blind-arch windows and industrial projecting sash do not read. |
| Features | 2.5 | Loggia arches/rail, storefront, centre doors and chimney present, but stepped parapet gables are three thin chimney-like posts per block, centre pediment/fanlight and smooth-stone pilasters token, loading docks and courtyard dormer absent. |
| Materials/color | 3.5 | Rough sandstone ashlar tone and brown ceramic-tile roof correct family; stone too uniform, trim/storefront contrast weak. |
| Footprint fit | 3.0 | Point-in-footprint identity strong (score 90, 1406 m2 outer boundary) and courtyard carved in model, but the polygon includes courtyard/loggia as solid and section proportions only approximate the plan inside it. |

Final scores: 3.5/3.0/2.5/3.5/3.0 = 3.10
Verdict: HELD
Largest discrepancy: Parapeted stepped gable fronts — the identifying silhouette in both photos — are reduced to thin posts in front of exposed gable roofs, and the corner wing/blind-arch and loading-dock features are missing.

Specific fix instructions:
- Build full stepped parapet gable walls across A and C fronts (stone, following roof slope in steps) and remove the post-like piers; lengthen C by c.6 m relative to A within the footprint.
- Add C corner wing with rounded-arch windows in blind arches, true lunette windows, centre-door fanlight/pediment with pilasters, and industrial projecting sash on B/C.
- Seat the loggia on its arches with parapet and half-gable roof; add courtyard/rear loading docks with slab roofs and the C courtyard dormer.
- Regression/detail pass: side bay rhythm regular and evidence-based, no regression; silhouette error is parapet-as-posts (chimney-like), fix per above. No prior judged round.

footprintProblem: courtyard-included-in-polygon

## Re-judge (stage 5, independent)
Evidence re-checked: cache-wv3 nomination/photos 90001775-01/-03, README stage-5 note, sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf). Full stepped parapet gable walls across A/C fronts, C lengthened c.6 m relative to A, corner wing with rounded-arch windows in blind arches, true lunettes, centre-door fanlight/pediment/pilasters, industrial projecting sash, loggia seated on piers with parapet/half-gable roof, and courtyard/rear loading docks plus C courtyard dormer all present; regression check: 5-/7-bay side rhythm regular, parapet silhouette no longer post-like, no chimney/spire substitution.
Scores: Massing/roof 4.0, Openings/bays 3.5, Features 3.5, Materials/color 3.5, Footprint fit 3.0.
Final scores: 4.0/3.5/3.5/3.5/3.0 = 3.60
Verdict: PASS
Largest discrepancy: Footprint polygon still includes the courtyard/loggia as solid outer boundary, so section proportions inside it remain approximate despite the carved courtyard plan.
footprintProblem: courtyard-included-in-polygon
