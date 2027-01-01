---
nrhp_ref: '80004014'
name: Barbour County Courthouse
state: west-virginia
county: barbour
city: Philippi
address: Court Sq.
gers_id: 68471ba1-79e4-4883-81c5-c65f9be20b6b
overture_version: 2
status: finished
held_reason: null
lon: -80.039245325
lat: 39.15251740833333
eave_height_m: 10.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004014
anchor:
  lon: -80.039245325
  lat: 39.15251740833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004c6661f4810254c06b8544358093434059cfff61810254c04162bb7b809343403c32569b7f0254c00ae12c80849343402937f691800254c0031ebd8685934340a00b34e9800254c061623dff879343406aad1ee6810254c0e454c61a8993434093ca6f2c830254c0c0acf5ea88934340a477e052840254c0727f3f468a9343408084bc79850254c097ebc8ec8793434003774595860254c0034ccfaa85934340a45a9fcd850254c039c1edbf84934340993ff042840254c08d695cee829343404c6661f4810254c06b85443580934340
  bbox:
  - -80.0394643
  - 39.1523501
  - -80.0390385
  - 39.1526573
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 80004014 — Barbour County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Romanesque Revival courthouse 1903-05, modified rectangle c.95x60 ft, 2.5 stories on raised basement, coursed quarry-faced striated sandstone with pinkish cast, colossal offset four-story tower with battered base, stringcourses, open belfry, pyramidal roof with chamfered corners and short spires, octagonal turret at south corner, steep wall dormers, hipped red pantile roof, arcuated openings, tripartite upper windows with colonettes, massive portal, rear demi-octagonal pavilion. Photos: stone front, tall tower left, wall gable centre, turret right, arched windows.


## Match decision

Point-in-footprint score 90, 673.4 m2 irregular footprint incl. tower/turret projections; accepted.
Anchor = footprint ring vertex-mean (-80.039245325, 39.15251740833333),
never the NRHP point [-80.03925059599999, 39.15254441400003]. Footprint 673.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.6 m, total 19.5 m from nomination
description + photo proportion; Overture height 7.475900650024414 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 3.40 HELD, pending re-judge): facade window behind portal suppressed, upper windows made tripartite with colonettes, belfry opened as dark arched voids between corner piers on all four faces, battered stepped tower base added, steep wall dormers break the hip (overhang reduced), rear demi-octagonal pavilion added. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 80004014 Barbour County Courthouse

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-80004014.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | 2.5-storey block, offset tower to 19.5 m, octagonal turret and wall gable present; hipped roof is an oversized smooth red pyramid swamping dormers. |
| Openings/bays | 3.0 | Arched openings regular on all sides, but portal at t=0.30 overlaps t=0.18 window, tripartite upper windows with colonettes absent, tower belfry is paired slots not open belfry. |
| Features | 3.5 | Tower stringcourses, corner spire cones, turret cone, steps and bands present; battered tower base, steep wall dormers and rear demi-octagonal pavilion token/absent. |
| Materials/color | 3.5 | Pinkish sandstone ashlar and red pantile roof palette correct; stone coursing/trim contrast weak. |
| Footprint fit | 3.5 | Point-in-footprint score 90, 673.4 m2 incl. tower/turret projections; rectangular main block approximates modified-rectangle plan. |

Final scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: The colossal tower and turret exist but the smooth oversized hip roof and closed belfry lose the Romanesque courthouse silhouette in the render.
Specific fix instructions:
- Suppress facade window behind portal; make upper windows tripartite with colonettes.
- Open the belfry (dark arched voids between corner piers), add battered tower base and chamfered pyramidal cap read.
- Break hip roof with documented steep wall dormers and rear demi-octagonal pavilion; reduce roof smoothness/overhang.
- Regression/detail: bay rhythm regular apart from portal overlap; spires are documented short spires, not statue error; dormers under-modelled.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against nomination sheet. Fixes land: portal no longer overlaps a facade window, upper windows are tripartite with colonettes, steep wall dormers break the hip, battered tower base/turret/pavilion masses are present, and sculpt.py opens the belfry as dark voids between corner piers on four faces (tower largely occluded in this view). Regression/detail: bay rhythm is regular, documented short spires are not a statue error, but the smooth red hip still dominates as an oversized pyramid and tower cap/belfry read weakly from the rendered angle. Footprint (673.4 m2 incl. tower/turret) remains a fair modified-rectangle trace.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The oversized smooth hip roof still swamps the dormers and weakens the Romanesque courthouse silhouette.
footprintProblem: none
