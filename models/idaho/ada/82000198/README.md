---
nrhp_ref: '82000198'
name: Fleharty, Alva, House
state: idaho
county: ada
city: Boise
address: 907 Hays St.
gers_id: a404811b-ebb9-480d-8700-876df1568994
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.200099275
lat: 43.62158
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000198
sculpt: sculpt.py
anchor:
  lon: -116.200099275
  lat: 43.62158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002953b7dce0c5dc0eb68667792cf4540c5e97f14d00c5dc0a55247228fcf454013a4085fce0c5dc0ac2f5c678dcf454032f1fdc3cc0c5dc0c8c6cdba90cf454002953b7dce0c5dc0eb68667792cf4540
  bbox:
  - -116.2002002
  - 43.6215028
  - -116.1999979
  - 43.6216573
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 82000198 — Fleharty, Alva, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-a-half-story...large two-slope roof with lateral ridgebeam...inset front porch...large shingled side gables" and "outset two-story polygonal bay at right" with sash on "the three forward angles"; small gabled dormer left of bay; square porch posts. Photo from northeast.

## Match decision

Point-in chosen a404811b v2 score90 dist0 area141m2, 10.4x13.8m in street frame; neighbours aa9393fe (6.1m SE, across Hays) and b936f843 (11.7m NW) rejected on side/address order.
Anchor = footprint ring vertex-mean (-116.200099275, 43.62158), never the NRHP point
(-116.20005073399994, 43.62156102200004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 8.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.72, 0.66, 0.55, 1], roof [0.32, 0.3, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Rear dormer/overdoor simplified; shingle patterns not differentiated.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: polygonal two-story bay reduced to a clapboard block with slit windows, not sash on three forward angles
footprintProblem: none

Point-in footprint and plan overlay fit well, and the lateral-ridge 1.5-story massing, inset porch and small dormer are present. But the large side gables are plain tan rather than shingled, the bay lacks its documented three-angle sash, and several elevations have sparse invented openings, so it falls below the pass mean despite a sound footprint match.

Fix round (stage-5, one round, scores/verdict unchanged): bay sash re-seated on the three forward angles (front + both bevels, both levels); upper story, bay upper and side gables now mid-tone shingle (roof material, lightened) over clapboard lower; plinth cap clipped to outline.

## Re-judge (stage-5)

Scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: shingled upper story and side gables merge into the brown roof mass and side/rear openings remain sparse, despite bay sash now seated on the three forward angles
footprintProblem: none

Candidate byte-identical to stage-5. Lateral-ridge massing, inset porch, dormer, two-story bay with sash on front and both bevels, and shingle-tone upper over clapboard lower all read; plinth clipped inside outline. Mean remains below the 3.5 pass threshold.

## Final re-judge (stage-6)

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: upper story and large side gables are plain pale panels rather than shaped shingles, and the polygonal bay's upper sash is partly clipped by its oversized tent-roof eave
footprintProblem: none

Independent z-buffered textured render of candidate.gltf (byte-identical to rounds/stage-6.gltf) against NPS Section 7 and photo: lateral-ridge 1.5-story massing, inset porch on square posts, small gabled dormer, and two-story polygonal bay at right all read, and side/rear elevations are now fenestrated. The pale upper now separates from the dark roof, but loses the documented shaped-shingle texture, and bay/dormer detail remains simplified. Mean below the 3.5 pass threshold; ships held with quality noted.
