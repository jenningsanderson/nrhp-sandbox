---
nrhp_ref: '82003036'
name: Gibbon Village Hall
state: minnesota
county: sibley
city: Gibbon
address: 1st Ave. and 12th St.
gers_id: ea50bd49-1c98-487e-afde-08260d1f1bd8
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.5263316
lat: 44.53445792
eave_height_m: 8.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003036
sculpt: sculpt.py
anchor:
  lon: -94.5263316
  lat: 44.53445792
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000090961469aca157c084937e0c67444640ba2ccb7caca157c017a3096f6a444640ffb5172cb0a157c0dbb86a436a444640e7734930b0a157c0ff1884036b444640ab6c697fb1a157c0f3e093f36a444640b1715875b1a157c0fabda8386944464011ab3fc2b0a157c0357a354069444640f95168b4b0a157c0a2ac29da66444640cb21f312ada157c048d7f1046744464090961469aca157c084937e0c67444640
  bbox:
  - -94.5264586
  - 44.5343888
  - -94.5261481
  - 44.5345158
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003036 — Gibbon Village Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1895 two-story brick Romanesque Revival/Medieval village hall on high Morton-granite basement, massive corner tower with battered/buttressed base as principal entrance via large semicircular arch + steep stair, open belfry with octagonal spire, carved name/date stone, crenellated main roofline (photo: stone/brick, arched side windows, tower at front corner).

## Match decision

Chosen GERS `ea50bd49-1c98-487e-afde-08260d1f1bd8` v1, score 90.0, dist 0.0 m,
area 266.6 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in GERS ea50bd49 score90 area267m2 chosen; overlapping afeb22ec 627m2 (score39.3, 0.7m) rejected as including later south/fire-hall addition visible in photo. Margin on identity by historic core size.
Anchor = footprint ring vertex-mean (-94.52633160, 44.53445792), never the NRHP point [-94.52618505699996, 44.534399663000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.6×14.0 m block on footprint axes (u at 180°, front at +v, centre offset -2.24,0.62), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 8.6 m / total 13.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.72, 0.58, 0.44, 1], ROOF [0.18, 0.18, 0.2, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — sibley 82003036 Gibbon Village Hall

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: model rectangle 24.6x14.0 m (344 m2) overfills the 267 m2 historic-core footprint and tower protrudes, while battered/buttressed tower base is absent
footprintProblem: wrong-shape

Critique: Corner tower with large arched entrance, steps, open belfry columns, octagonal spire and front/back crenellations are present and read against the photo; side openings are sparse (3 bays) and plain arched. Granite basement is only a trim band, carved name/date stone is a blank block, and cone top (14.6 m) exceeds stated total height 13.6 m. Regression/detail: crenellation regular, spire is a spire not statue, no dormers/signage invented.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
