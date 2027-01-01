---
nrhp_ref: '86003591'
name: Watonwan County Courthouse
state: minnesota
county: watonwan
city: St. James
address: Seventh St., S. and Second Ave., S.
gers_id: 1027da71-bb36-4f5c-a4ea-4abf2fa2403e
gers_ids:
- 1027da71-bb36-4f5c-a4ea-4abf2fa2403e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.62569278
lat: 43.98129087
eave_height_m: 9.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003591
sculpt: sculpt.py
anchor:
  lon: -94.62569278
  lat: 43.98129087
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009bb635d80aa857c048f8dedfa0fd4540a53b3e100fa857c0f7d7e19e9dfd454041f56adb0ba857c07e64840195fd45406d10f7a207a857c03bc5aa4198fd45409bb635d80aa857c048f8dedfa0fd4540
  bbox:
  - -94.6259194
  - 43.9811098
  - -94.6254661
  - 43.981472
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003591 — Watonwan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1895-96 Romanesque Revival, 60x120 ft, light-brown mottled pressed brick/Kasota stone trim, rockfaced limestone foundation, two stories, hipped roof, square 3-story NW tower (shortened c.1930, hipped roof, rounded-arch 3rd-story windows, stone plaque), round 2-story NE tower with conical roof, north entrance right of centre with 3 limestone arches on granite columns + large semicircular window above, west 2-story rounded bay, south projecting square corner/central bays, rectangular+rounded-arch windows, limestone bands. 1971/81 SE additions are separate footprint, not modelled. Photos viewed looking SE/SW.

## Match decision

Chosen GERS score 38.1, dist 1.9m, area 776.6m2, margin 19.0 over 897.9m2 SE addition footprint (rejected as historic courthouse: nomination additions). Footprint 23.4x33.0m vs documented 18.3x36.6m: towers/bays inflate width; frame rooted in footprint.
Anchor = footprint ring vertex-mean (-94.62569278, 43.98129087), never the NRHP point [-94.62583315399996, 43.98121985500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.6x33.0 m frame (u at 28°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 9.0 m / total 13.2 m from story count, nomination dimensions and photo proportion.
Palette wall [0.62, 0.42, 0.3, 1] roof [0.28, 0.27, 0.3, 1] accent [0.85, 0.78, 0.62, 1] texture brick, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86003591 Watonwan County Courthouse

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.0/3.0/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: main rectangle is 23.6x33.0 m against documented 60x120 ft (18.3x36.6 m), so towers sit inside a too-wide/too-short block and south projecting bays are absent
footprintProblem: wrong-shape

Massing/roof: hipped two-story block with square NW tower and round NE conical tower is recognisable from photos, but proportions are squat/wide, the west two-story rounded bay is a rectangular box, south square corner/central projections are missing, and tower height exceeds the declared total. Openings/bays: north triple entrance arches, large arch above, tower arches and regular side windows are present; the semicircular window reads as a tall arch and side/rear rhythm is generic. Features: limestone bands, plaque, entrance columns/steps present; rockfaced foundation, foliated capitals/spandrels absent, chimney undocumented. Materials/color: light-brown mottled brick/Kasota trim palette is right. Footprint fit: correct building (additions rejected), wrong proportions.

Regression/detail check: Stage-3 bands/plaque/columns do not disturb regular window spacing; silhouette towers are correct in kind (square vs round/conical), no statue/spire confusion, but the added chimney lacks evidence.
