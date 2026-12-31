---
nrhp_ref: 1048768
name: Central Pacific Railroad Depot
state: nevada
county: pershing
city: Lovelock
address: 1005 W. Broadway Ave.
gers_id: 9f78bc83-4251-4196-a0ff-f5c9f982df74
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.47366525
lat: 40.17987765
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000300
anchor:
  lon: -118.47366525
  lat: 40.17987765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5008926509e5dc0d1cc936b0a174440b804e09f529e5dc0db03087a0317444065deaaeb509e5dc0353b9c0a021744408a1c226e4e9e5dc02b0428fc08174440c5008926509e5dc0d1cc936b0a174440
  bbox:
  - -118.473793
  - 40.1797498
  - -118.473537
  - 40.1800055
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: 2ef486dc-d918-4bbf-886d-27f1dee7cb58
  rejudge_agent: 49ca8180-eeb6-420e-8b70-31c6d226e2e4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000300 — Central Pacific Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Central Pacific Railroad Depot, Lovelock (Stick/Eastlake combination depot).
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Large wood-frame depot
on concrete foundation, open wood platform/deck with balustered railings on
E/W/N, wood-shingle roof. Southern (baggage) portion 1.5-story, side-gable,
wide unenclosed eaves, boxcar siding in eaves, decorative weatherboard with
flat-board panel trim (sill/door/window surrounds, cornice, mid-height belt
board on gable end), eave brackets (cross braces on gable, angled pairs on
long sides); W baggage elevation two paired + one single 2/2 sash and three
12-light half-glazed doors with 3-light transoms, E two doors + two window
pairs + two 2-light half windows, S paired window + two gable half windows +
white LOVELOCK sign board + turned/jig-sawn finial. Northern portion full
two stories, front/rear-facing gable, panel trim + three belt courses with
X-panel half-timber imitation and scallop pendant course, vertical-board
upper cladding, tripartite brackets, octagonal bay with shed roof on W
(6/6 centre, 4/4 flanks), double doors NW corner, paired 2/2 second floor W,
finial + gable cross-bracing, N elevation two 2/2 first + three smaller 2/2.
MATCH FLAG (reassigned by size): top candidate 88028739 (163.5 m2, 16.8x9.7 m)
too short for two-part depot; chosen 9f78bc83 (272.1 m2, 26.7x10.1 m, 6.5 m,
score 33.5) overlapping offset trace. Anchor = ring vertex-mean.
Frame u=NE along depot (north end +u), v=NW; front/platform side -v.

## Match decision

Reassigned by size: rejected top-scored 88028739 (163.5 m2, 16.8 m long, 5.0 m) as too short for the documented two-part (baggage + two-story) depot; chosen 9f78bc83 (272.1 m2, 26.7x10.1 m, 6.5 m, score 33.5). The two traces overlap offset — duplicate-trace/footprintProblem candidate, anchor unverified. Anchor = footprint ring vertex-mean (-118.47366525, 40.17987765),
never the NRHP point. Footprint 272.1 m2, dist 6.5 m,
score 33.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.4 m. Baggage eave 4.2/ridge 6.8 m, north eave 6.4/ridge 9.4 m from Photos 1-3 proportion; Overture height 2.58 m rejected as ML roof fragment.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: northern transverse gable lowered (eave 6.4->6.1 m, ridge 9.4->8.6 m) and overhangs trimmed (0.9->0.55 m north, 0.7 m baggage) toward photo proportion. Bay rebuilt truly half-octagonal with angled 4/4 flanks and shed roof; X-panel half-timber, scallop pendant course, paired eave brackets, tripartite clusters and front-gable cross-bracing added as geometry. Duplicate overlapping traces not resolved (unsure-match retained, footprint unchanged). Regression check vs stage 3 (render): platform/balustrade, regular doors/windows, finials and sign board retained.

## Judge reviews

# Judge review — 04000300 Central Pacific Railroad Depot

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photos: two-part depot, platform+balustrade, paired/single sash and half-glazed doors, octagonal W bay, belt/X/scallop courses, finials, LOVELOCK sign. Render has platform, regular doors/windows, finials and sign board, but bay is rectangular, brackets/X-panels/scallops essentially absent, north gable proportions too tall/wide vs photos.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 3, openings 3, features 3, materials 4, footprint 3.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Northern two-story transverse gable is oversized/overhanging (0.9 m eaves, ridge 9.4 m) and dominates the 1.5-story baggage wing; Stick/Eastlake identity (brackets, X-panels, octagonal bay) is only token bands/squared bay.
footprintProblem: unsure-match

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Reduce north roof overhang/height toward photo proportion, make bay truly octagonal with shed roof, add paired eave brackets, X-panel and scallop courses as geometry, restore tripartite brackets; verify duplicate overlapping traces (88028739 vs chosen 9f78bc83) before changing footprint.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 (two-part Stick/Eastlake
depot, platform/balustrade, paired/single 2/2 sash and half-glazed
doors, octagonal west bay, belt/X-panel/scallop courses, finials,
LOVELOCK sign, Southern Pacific yellow/brown trim/green roof/white
sash) + Photos 1-3 in tranche cache, README match record,
depth-buffer renders of candidate vs stage-3. Fix verified: northern
transverse gable lowered and overhangs trimmed, bay rebuilt
half-octagonal with angled flanks and shed roof, X-panel half-timber,
scallop course, paired/tripartite brackets and gable cross-bracing
added as geometry. Regression check vs stage 3: platform/balustrade,
regular door/window rhythm, finials and sign board retained, no
irregular openings; added gable ornament is small/busy at render
scale but documented. Remaining: northern two-story gable/roof still
dominates the 1.5-story baggage wing beyond photo proportion, and
the documented yellow walls/green roof colour identity is absent
(cream walls, dark roof). Duplicate overlapping traces unresolved.
Re-Judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Northern transverse gable and roof mass still oversized/dominant vs the baggage wing in Photos 1-3, with SP yellow/green-roof colours missing; duplicate-trace footprint (chosen 272.1 m2, 6.5 m, score 33.5) unresolved.
footprintProblem: unsure-match
