---
nrhp_ref: 92000116
name: Washoe County Library--Sparks Branch
state: nevada
county: washoe
city: Sparks
address: 814 Victorian St.
gers_id: 4b9a6032-d0fa-4ec6-b70e-c7d00338b5e8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.75341077857142
lat: 39.53509545714286
eave_height_m: 5.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000116
anchor:
  lon: -119.75341077857142
  lat: 39.53509545714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000fbf6bf6d37f05dc0e27327d87fc443406737e96c37f05dc0f953991881c443406071dd3939f05dc017c9682e81c44340ddeee53e39f05dc09badbce47fc443402aa09adc39f05dc0bf277bf07fc443404e0350d639f05dc097fcf4447cc44340fbf3233438f05dc0020f0c207cc4434007150b3238f05dc091f7054f7cc44340618e1ebf37f05dc0e4f560527cc4434031ae5d7f37f05dc00e750e547cc4434031ae5d7f37f05dc0144ceb257cc44340c185860f36f05dc07f8c14257cc443407fc40a1236f05dc085494cab7cc443409706d90d36f05dc04db450d77fc44340fbf6bf6d37f05dc0e27327d87fc44340
  bbox:
  - -119.7535316
  - 39.535038
  - -119.7532992
  - 39.5351923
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

# 92000116 — Washoe County Library--Sparks Branch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1931 one-story Mediterranean Revival brick library on high basement, Flemish bond dark/light red, brick quoins, wide beltcourse basement/main, pilaster strips separating bays, low-pitch red-tile hipped roof overhanging bracketed eaves, symmetrical facade central gabled pavilion, semicircular arched entrance twinned L-shaped staircases (Section 7; photo front/side).

Cache: `cache-tranche2-5b/92000116-Text.pdf`, `92000116-Photos.pdf`, `92000116-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 34.0, 6.0 m, name 'Sparks Heritage Museum', 288 m2. Anchor = footprint ring vertex-mean (-119.7534108, 39.5350955),
never the NRHP point. Footprint 288 m2, score 34.0, dist 6.0 m,
Overture name 'Sparks Heritage Museum', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 3 side/rear bays, 1 floor(s),
   arch openings, features ['gables_front1', 'steps', 'bands'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 5.4 m, total 7.4 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 7.50372838973999 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 15.5x13.8 m, central pavilion with arched entrance, twin stairs, pilaster strips, rectangular front sash.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 92000116 Washoe County Library--Sparks Branch

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/92000116-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.0 = 2.60
Verdict: HELD
Largest discrepancy: Main block 21.5x22.3 m (479 m2 vs 286 m2 footprint) under a dominant hip; central gabled pavilion, semicircular arched entrance and twin L staircases missing, front windows arched instead of rectangular sash in photo.
footprintProblem: too-big

## Assessment
Brick Mediterranean Revival form and red-tile hip are present at inflated scale with the identity entrance absent.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 15.5x13.8 m, central pavilion with arched entrance, twin stairs, pilaster strips, rectangular front sash.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 15.5x13.8 m, central pavilion with arched entrance, twin stairs, pilaster strips, rectangular front sash.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

