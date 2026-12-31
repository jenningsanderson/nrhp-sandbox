---
nrhp_ref: '86002208'
name: Terteling, Joseph A., House
state: idaho
county: latah
city: Potlatch
address: 1015 Fir St.
gers_id: eed4686b-3b0d-4030-8220-41cf937c3aee
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.9008891625
lat: 46.926034275
eave_height_m: 6.0
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002208.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002208.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002208
sculpt: sculpt.py
anchor:
  lon: -116.9008891625
  lat: 46.926034275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d9655309aa395dc06d9a2d0f887647402c64ae0caa395dc07a0668b686764740524fd5f3a4395dc03212eb9e867647404012f6eda4395dc04f67ddf5887647404b557f29a8395dc0c6dff60489764740b695a828a8395dc031aa567089764740c7873485a9395dc0d7a60c7789764740e5e5fa88a9395dc0431b800d88764740d9655309aa395dc06d9a2d0f88764740
  bbox:
  - -116.901004
  - 46.9259833
  - -116.9006915
  - 46.9260701
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002208 — Terteling, Joseph A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story rectangular 30x42ft brick house, only brick company house, gable overhang roof exposed rafters, faces west centered glass door, east door off-center south, open-post west porch full facade length with brick railing/posts, recessed southeast porch one brick post, northeast porch enclosed brick with two casements, double-hung three-over-one windows, first-story brick relieving arches (plain flat sash), composition roof. Photo from southwest: full-width porch, brick chimney, side windows.

## Match decision

Top candidate 8.4x27.9m N-S strip contradicts documented 9.1m west front x12.8m depth and is rejected; chosen east-of-Fir footprint 23.8x9.6m contains documented house at west end merged eastward, too-big; house modelled at documented size. Chosen eed4686b-3b0d-4030-8220-41cf937c3aee v4 score 24.9, dist 15.1 m,
area 187.9 m2. Anchor = footprint ring vertex-mean (-116.9008891625, 46.926034275),
never the NRHP point (-116.90117143799995, 46.92609928400003).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 6.0 m / total 8.8 m from nomination form, documented dimensions
and photo proportion. Wall [0.5, 0.25, 0.18, 1], roof [0.36, 0.34, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

East gable end windowed both floors plus gable window, first-story brick relieving arches, exposed-rafter brackets, enclosed northeast porch with casements; documented-size brick house retained in merged outline. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.55, 0.27, 0.19, 1], roof [0.36, 0.34, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 6.0 m / total 9.35 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 86002208 Terteling, Joseph A., House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 2.5
- mean: 3.40

## Verdict
HELD

## Largest discrepancy
Chosen outline merges eastward (23.8x9.6 m vs documented 30x42 ft) so footprint fit is capped; one gable end blank, relieving arches absent.

## footprintProblem
too-big

Full-width brick-railed west porch, brick walls/chimney and gable roof match photo well.

## Independent re-judge (stage-5 candidate)

East gable windowed both floors, relieving arches, rafter brackets, enclosed northeast porch and full-width west porch all read; too-big cap stands.

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Chosen outline merges eastward (23.8x9.6m vs documented 30x42ft house), capping footprint fit
footprintProblem: too-big
