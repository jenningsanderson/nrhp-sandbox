---
nrhp_ref: '83000287'
name: University of Idaho Gymnasium and Armory
state: idaho
county: latah
city: Moscow
address: University of Idaho campus
gers_id: c3417ecd-cb96-4a97-8d48-c3d7f5840428
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.0123137625
lat: 46.726424287499995
eave_height_m: 11.5
total_height_m: 14.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000287.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000287.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000287
sculpt: sculpt.py
anchor:
  lon: -117.0123137625
  lat: 46.726424287499995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009ead28caca405dc0c2b8c08af85c4740472fb484c6405dc0bcb3d194f85c47407dcf4884c6405dc0c32e8a1ef85c474054596f2fc4405dc0d46b6924f85c474025d5d237c4405dc0a15923ccfe5c47404d4bac8cc6405dc0901c44c6fe5c474083eb408cc6405dc036bdd584fe5c4740987a27b0ca405dc0d1819b7bfe5c474063da92b0ca405dc0bfcef2e1fe5c474050d9fa33cd405dc0ad9113dcfe5c4740327b3430cd405dc061d229d9fb5c47402c0318e0cc405dc0f69100dafb5c4740cde3d5decc405dc04449edeafa5c474008fc862ecd405dc0af8916eafa5c4740b5fd2b2bcd405dc0d46b6924f85c4740d44dbdc9ca405dc051e97129f85c47409ead28caca405dc0c2b8c08af85c4740
  bbox:
  - -117.0125246
  - 46.726322
  - -117.0119742
  - 46.7265284
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000287 — University of Idaho Gymnasium and Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular 64x129ft plan, two full brick stories over tall stone basement fully above grade on north side of sloping site; complex roof, long front-to-back ridge stopping short of end walls, end pavillions projecting slightly with hipped laterally-ridged sections; main entrance east end, secondary entrances centered on other walls, shouldered flatheaded parapets breaking modillioned eaves, stone coping, pike niche, Palladian window group with round-headed centre (plain flat sash), outset front porch with notched parapet over round-arched entrance, broad parapeted steps, side entrances to basement, upper rectilinear windows, first-story round/segmental heads, squat basement windows; converted to architecture classrooms, connected at rear to modern buildings. Photo from east (Albion sibling supplementary, not this building).

## Match decision

Top-scored name-similar candidates (Swim Center/Library/Student Union, 97-153m) rejected as wrong buildings; Art & Architecture South footprint 42.0x22.8m, 6.2m from point, matches documented 39.3x19.5m plan plus projecting pavillions and the nomination's architecture-department conversion. Chosen c3417ecd-cb96-4a97-8d48-c3d7f5840428 v2 score 33.8, dist 6.2 m,
area 889.9 m2. Anchor = footprint ring vertex-mean (-117.0123137625, 46.726424287499995),
never the NRHP point (-117.01212211399996, 46.72626642000006).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 11.5 m / total 14.55 m from nomination form, documented dimensions
and photo proportion. Wall [0.52, 0.28, 0.2, 1], roof [0.36, 0.34, 0.33, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

End pavilions project with hipped roofs, main ridge stops short, shouldered parapets with stone coping, modillion brackets, Palladian group with round-headed centre, arched porch entrance with parapeted steps, wider windows on all faces over stone basement. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.56, 0.3, 0.21, 1], roof [0.34, 0.32, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 11.5 m / total 14.55 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 83000287 University of Idaho Gymnasium and Armory

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 2.5
- openings/bays: 2.5
- features: 2
- materials/color: 3
- footprint fit: 3.5
- mean: 2.70

## Verdict
HELD

## Largest discrepancy
Oversized low hip roof swallows end pavillions, shouldered parapets and modillioned eaves; Palladian group and arched porch entrance do not read, windows sparse/narrow.

## footprintProblem
none

Brick-over-stone-basement massing and footprint proportions match documented plan.

## Independent re-judge (stage-5 candidate)

Projecting pavilions, stone basement and wider windows are present, but windows remain narrow/sparse and porch is a flat slab; claimed Palladian/modillion detail is invisible in render.

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Oversized low hip roof still swallows the end pavilions and shouldered parapets, and the Palladian group/arched porch do not read
footprintProblem: none
