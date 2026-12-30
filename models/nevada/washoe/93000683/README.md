---
nrhp_ref: 93000683
name: Southside School
state: nevada
county: washoe
city: Reno
address: 190 E. Liberty
gers_id: 0ec9d1c7-bd47-412a-9f97-33488ad8b166
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.808825665
lat: 39.52227256
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000683.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000683.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000683
anchor:
  lon: -119.808825665
  lat: 39.52227256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000cb44b698c4f35dc08c8a9356d7c24340a2e2491cc3f35dc0270dda50d6c243406d2e4844c2f35dc0bcccb051d6c24340ea0a11cbc1f35dc074907ccad6c2434091f0bdbfc1f35dc038e85c9bd7c2434085e6dfd3c1f35dc0866bff14d8c24340de8d0585c1f35dc09746825fd9c243403849980ec2f35dc01a53b0c6d9c24340442564d6c1f35dc049ebb996dac24340493b246bc3f35dc0904fc8cedbc24340ae31433ec3f35dc01ef00a8edcc24340ae31433ec3f35dc077d9af3bddc24340e3fc4d28c4f35dc0057af2faddc24340722a638dc4f35dc065822beaddc243400c6256dec4f35dc05f0dabd3dcc2434029e8f692c6f35dc071e82d1edec24340a0d0a1c2c7f35dc0ae1287c7d9c24340dc645419c6f35dc0a99d06b1d8c24340d0888851c6f35dc0eb64ba21d7c2434018b14f00c5f35dc0270dda50d6c24340cb44b698c4f35dc08c8a9356d7c24340
  bbox:
  - -119.8090674
  - 39.5221654
  - -119.8086865
  - 39.5224035
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000683 — Southside School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1936 tall two-story red brick Art Deco school annex, angled corner lot central entrance toward corner, main gabled roof ridge N-S bisected by five-sloped hipped roof, two-story one-bay north wing, one-story seven-sided south wing, concrete basement, brick quoins, recessed spandrels crest 'S', large glass 3/3 + 9-lite awning windows (Section 7; photo corner front).

Cache: `cache-tranche2-5b/93000683-Text.pdf`, `93000683-Photos.pdf`, `93000683-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 90, point-in, 562 m2. Anchor = footprint ring vertex-mean (-119.8088257, 39.5222726),
never the NRHP point. Footprint 562 m2, score 90.0, dist 0.0 m,
Overture name 'University of Nevada, Reno - K-12 Robotics Center', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 4 side/rear bays, 2 floor(s),
   rect openings, features ['frontispiece', 'bands', 'steps'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.4 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 9.837252616882324 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 22.5x17.6 m, north wing, seven-sided south wing with cone cap, crest medallion on frontispiece.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 93000683 Southside School

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/93000683-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.0 = 2.60
Verdict: HELD
Largest discrepancy: Main block 33.1x24.5 m (810 m2 vs 559 m2 footprint); angled corner entrance, north two-story wing and seven-sided south wing missing, roof dominates.
footprintProblem: too-big

## Assessment
Red brick Art Deco block with entrance frontispiece is present at inflated scale; wing composition in Section 7 is absent.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 22.5x17.6 m, north wing, seven-sided south wing with cone cap, crest medallion on frontispiece.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 22.5x17.6 m, north wing, seven-sided south wing with cone cap, crest medallion on frontispiece.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

