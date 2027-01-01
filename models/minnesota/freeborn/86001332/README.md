---
nrhp_ref: '86001332'
name: Wedge, Dr. Albert C., House
state: minnesota
county: freeborn
city: Albert Lea
address: 216 W. Fountain St.
gers_id: 5e7448d0-5aca-4b96-b822-0da8ae3e3001
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.36981987
lat: 43.65183032
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001332
sculpt: sculpt.py
anchor:
  lon: -93.36981987
  lat: 43.65183032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000025427e91ab5757c02ce79ce96fd345407e593563ac5757c0c1a673ea6fd3454049b9a063ac5757c06995f48b6dd345404af3226ea95757c0d4d51d8b6dd345408093b76da95757c07f130a1170d3454025427e91ab5757c014d3e01170d3454025427e91ab5757c02ce79ce96fd34540
  bbox:
  - -93.3698968
  - 43.6517805
  - -93.3697161
  - 43.6518576
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001332 — Wedge, Dr. Albert C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Dr Albert C. Wedge House, shingle-style Queen Anne 2.5 stories, clapboard + stagger-butt/fish-scale shingles, rusticated sandstone foundation, asphalt complicated gabled roof, semicircular 2-story west bay, 2-story round shingled east tower with bellcast roof, 1-story angled flat-roof west-front bay, 2nd story projecting over offset-east front entrance, open raised platform porch, small 2nd-story front porch, half-timber/plaster simulation under front 2nd windows, varied Queen Anne windows (photo: round tower, arched porch, gables).

## Match decision

Chosen GERS `5e7448d0-5aca-4b96-b822-0da8ae3e3001` v2, score 36.6, dist 3.4 m,
area 122.4 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 3.4m'].
GERS 5e7448d0 score36.6 dist3.4m area122m2; margin 12.5. Height 8.17m in Overture consistent with 2.5 stories + tower.
Anchor = footprint ring vertex-mean (-93.36981987, 43.65183032), never the NRHP point [-93.36973606099997, 43.65175033000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6×8.5 m block on footprint axes (u at 180°, front at +v, centre offset -1.08,1.25), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 7.2 m / total 10.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.84, 0.78, 0.66, 1], ROOF [0.32, 0.3, 0.3, 1],
texture shingle. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — freeborn 86001332 Wedge, Dr. Albert C., House

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: one-story angled flat-roof west-front bay and projecting second story over offset entrance are absent; bellcast tower roof is a straight cone
footprintProblem: none

Critique: Complicated gabled shingle-style massing, round east tower, semicircular west bay, raised platform porch with rail, small upper porch, chimney and tan shingle palette match text/photo in broad form. Clapboard vs stagger-butt/fish-scale shingle patterns, half-timber/plaster simulation, arched porch detail and varied Queen Anne windows are simplified; rectangular block plus protrusions overfill the 122 m2 irregular footprint. Regression/detail: openings mostly regular, tower/bay silhouettes approximate, no dormer/statue invention.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
