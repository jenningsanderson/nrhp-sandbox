---
nrhp_ref: '79000802'
name: Lewiston Methodist Church
state: idaho
county: nez-perce
city: Lewiston
address: 805 6th Ave.
gers_id: fea46392-1871-4808-882b-474c72d36df3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
lon: -117.0212344
lat: 46.4147415
eave_height_m: 9.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000802
sculpt: sculpt.py
anchor:
  lon: -117.0212344
  lat: 46.4147415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000001b221495a415dc0883144a918354740fc0e8f0e59415dc0a07312a518354740b5311b0959415dc08dfcb0941b354740b866e1a15e415dc0ec32fca71b35474023be13b35e415dc026b2c5241235474095aaa3995d415dc03ef493201235474000ebcc985d415dc04ab6ba9c12354740906c09545a415dc0bbfbd2911235474001b221495a415dc0883144a918354740
  bbox:
  - -117.021405
  - 46.4146157
  - -117.0210593
  - 46.4149065
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000802 — Lewiston Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Romanesque Revival massive reddish random-coursed sandstone church, square-planned hip-roofed, large parapeted gables on both streetside elevations (NE corner 6th Ave/8th St), outset buttressed battlemented towers flanking/joining at corner, round/round-arched/segmentally-arched openings stained glass, main entrance Sixth via steps square-arched inset porch square columns between towers. Photo corner view: twin crenellated towers, steep gable, arched windows.

## Match decision

Chosen fea46392 v4 (score 90, point-in-footprint, 26.5x32.1 m); rejected 2a16594e east annex-scale block and named Truth Baptist. South/west streetside elevations modeled with towers/gables.
Anchor = footprint ring vertex-mean (-117.0212344, 46.4147415), never the NRHP point
(-117.02115845699996, 46.41469948300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.5x32.1 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.6 m / total 14.6 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.4, 0.3, 1], roof [0.36, 0.32, 0.29, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture stone.
Gaps: Tower heights from photo proportion; interior dome not modeled. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. West streetside parapeted gable added mirroring south (arch/disc openings), corner towers battlemented on all edges joining at SW corner, hip lowered so gables/towers dominate, buttresses on both streetside elevations, inset entry porch columns/slab seated over steps. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 3/3/4/3/4 = 3.40, HELD, footprintProblem: none. Largest discrepancy: shallow parapeted gables sunk in dominant hip, short towers, oversized pale crenellation.

Hip lowered (ridge 10.7 m); both streetside gable blocks narrowed to 9 m, walls raised to 11.9 m and steep gables to 14.6 m total with gable arch openings; corner towers raised to 13.2 m with sandstone (wall-material) caps and smaller stone merlons replacing oversized pale-trim crenellation.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 79000802

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Only the south streetside elevation gets a parapeted gable and battlemented towers; the west streetside gable/towers joining at the corner are missing and the hip roof dominates.
footprintProblem: none

Point-in footprint, massive square-planned sandstone church, round-arched openings, corner towers and stepped south entry read; buttresses, battlements beyond the south edge and stained-glass variety are crude.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Both streetside parapeted gables are shallow triangles sunk into a dominant hip roof and the battlemented corner towers are short with oversized pale-trim crenellation, against the steep gables and tall towers in the photo.
footprintProblem: none

Regression check vs stage-3 (3.20): improved, no regression. West gable/towers joining at the corner, buttresses on both streetside elevations, round-arched openings and inset entry porch are now present; side openings are sparse.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: flat vs stage-5 3.40; smaller stone merlons improve crenellation, hip dominance remains, no regression.

Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Raised parapeted gables still sink behind the dominant hip and hollow battlemented corner towers read short/square, with sparse streetside round-arched openings vs the tall photo towers/gables.
footprintProblem: none
