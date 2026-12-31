---
nrhp_ref: '72000436'
name: Bear Lake Stake Tabernacle
state: idaho
county: bear-lake
city: Paris
address: Main St.
gers_id: 9e398b97-0586-4cf9-848f-9a6d972c440c
overture_version: 2
status: finished
held_reason: null
lon: -111.4002823
lat: 42.225776825
eave_height_m: 8.6
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000436
sculpt: sculpt.py
anchor:
  lon: -111.4002823
  lat: 42.225776825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000040c1c58a9ad95bc012bb5bfee81c4540666a12bca1d95bc00c40a374e91c4540361488e8a1d95bc092369f84e31c4540106b3bb79ad95bc003f2800de31c454040c1c58a9ad95bc012bb5bfee81c4540
  bbox:
  - -111.4005071
  - 42.2256791
  - -111.4000575
  - 42.2258745
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000436 — Bear Lake Stake Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Romanesque Revival tabernacle 1884-89, red sandstone principal material, six-story bell tower, overall dimensions 127ft6in x 73ft4in, steep shingled gable roof, round-arched windows two levels along long side, tower with arched belfry openings, clock, steep pyramidal/spired cap with finials, buttressed stone walls. Photos looking north at southwest side: tower west end, long nave, arched sash rows.

## Match decision

Named 'Paris Tabernacle' point-in outline 726m2/36.2x20.1m converges with documented 38.9x22.4m overall dimensions. Chosen 9e398b97-0586-4cf9-848f-9a6d972c440c v2 score 106.7, dist 0.0 m,
area 726.4 m2. Anchor = footprint ring vertex-mean (-111.4002823, 42.2257768),
never the NRHP point (-111.40018058499999, 42.22577782600007).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.6 m / total 13.8 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.62, 0.48, 0.38, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 72000436

Scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: The six-story tower is capped by a low plain pyramid instead of the steep spired cap with gablets, clock and finials in the photos, and the nave roof pitch is too shallow.
footprintProblem: none

Nomination/photos: red-sandstone Romanesque tabernacle, 127ft6in x 73ft4in, steep shingled gable, two levels of round-arched windows, buttresses, tall west tower with arched belfry, clock and steep spired cap. Model: correct long nave/tower massing, stone colour and two window rows in the named footprint, but windows are plain rectangles, buttresses/clock absent, tower cap and nave pitch simplified.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): steepened nave ridge to 15.2 m and tower cap to a steep spire with gablets, corner/central finials and clock discs; round-arched windows both levels and belfry; stepped buttresses. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Tower cap and clock remain simplified beside the ornate spired cap, gablets and finials in the photos.
footprintProblem: none

Re-judge of current candidate.gltf (z-buffered texture-aware front/back/ends/plan/iso vs Section 7/photos): steepened nave, steep spire with gablets/finials/clock discs, round-arched windows both levels and stepped buttresses are all visible; no regression. Named point-in footprint fits documented dimensions.
