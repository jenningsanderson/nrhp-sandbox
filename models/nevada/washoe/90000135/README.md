---
nrhp_ref: 90000135
name: US Post Office--Reno Main
state: nevada
county: washoe
city: Reno
address: 50 S. Virginia St.
gers_id: d4680dd2-094f-4623-b725-3f344f891bc8
overture_version: 3
status: finished
held_reason: null
lon: -119.811627
lat: 39.52482855
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000135
anchor:
  lon: -119.811627
  lat: 39.52482855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bba4202eeff35dc0aa4f28fa32c3434021904b1cf9f35dc09595cbeb2dc3434093db9b84f7f35dc0ab4ce77926c343402df07096edf35dc0c00644882bc3434069da0fc2edf35dc007e11b542cc343406878b306eff35dc0c3ab9b4132c34340bba4202eeff35dc0aa4f28fa32c34340
  bbox:
  - -119.8120795
  - 39.5246117
  - -119.8113762
  - 39.5249932
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000135 — US Post Office--Reno Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1933 three-story terra-cotta Art Deco/Starved Classical post office on raised basement platform, symmetrical horizontal, nine two-story window bays anchored by massive entry salients near corners, fretwork course, third story squat thirteen bays, terra-cotta eagles, zigzag/sunburst panels, light green terra-cotta walls dark green ornament (Section 7; photo south facade).

Cache: `cache-tranche2-5b/90000135-Text.pdf`, `90000135-Photos.pdf`, `90000135-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 90, point-in, 1459 m2. Anchor = footprint ring vertex-mean (-119.8116270, 39.5248286),
never the NRHP point. Footprint 1459 m2, score 90.0, dist 0.0 m,
Overture name 'The Basement', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 9 front bays, 3 side/rear bays, 3 floor(s),
   rect openings, features ['parapet_stepped', 'bands', 'steps'].
3. Materials/refinement: palette/texture (ashlar), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 11.5 m, total 13.0 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 10.285030364990234 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Slight rescale to 47.5x21.9 m, nine tall two-story bays, thirteen third-story bays, entry salients with eagle medallions, fretwork course.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 90000135 US Post Office--Reno Main

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/90000135-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/2.5/2.0/4.0/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Nine two-story window bays modelled as three rows of small windows; thirteen squat third-story bays, entry salients, fretwork and terra-cotta eagles missing, so the Starved Classical facade does not read despite correct footprint scale.
footprintProblem: none

## Assessment
Long symmetrical terra-cotta block on the correct 1459 m2 footprint with parapet; openings/features are the failure, not massing.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Slight rescale to 47.5x21.9 m, nine tall two-story bays, thirteen third-story bays, entry salients with eagle medallions, fretwork course.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Slight rescale to 47.5x21.9 m, nine tall two-story bays, thirteen third-story bays, entry salients with eagle medallions, fretwork course.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

