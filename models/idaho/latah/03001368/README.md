---
nrhp_ref: 03001368
name: White Spring Ranch
state: idaho
county: latah
city: Genesee
address: 1004 Lorang Rd.
gers_id: d0275b5d-e6d0-4476-bfd5-a6f165b0794c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.94939785714284
lat: 46.57760471428571
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001368
sculpt: sculpt.py
anchor:
  lon: -116.94939785714284
  lat: 46.57760471428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000eaaeec82c13c5dc0a2427573f1494740d7db662ac43c5dc0433a3c84f14947409015fc36c43c5dc06e693524ee4947402b508bc1c33c5dc06e693524ee494740fbcbeec9c33c5dc087f9f202ec4947407364e597c13c5dc0e7012cf2eb494740eaaeec82c13c5dc0a2427573f1494740
  bbox:
  - -116.949476
  - 46.577513
  - -116.949311
  - 46.577683
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001368 — White Spring Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

White Spring Ranch house: two-story T-shaped 1904 section joined to 1.5-story original wing (14x22ft) north and two one-story 1890 additions northwest (33x17ft double-gabled wing with kitchen cupola), east facade boxed bay on original section with paired 1/1 windows and hood roof, window above bay under scrollwork bargeboard, porch between wing and T-section with turned posts fan brackets spindle balustrade two doors, deck roof with spandrel and narrow front-gabled second-story porch, bay window southern east facade, paired second-floor windows decorative shingles finial, south narrow gable over two windows dentils pent roof, shake roof, three brick chimneys, clapboard paint worn. Photo 1 of 8 looking northwest.

## Match decision

candidate d0275b5d score20.9 dist42.3m area214.6m2 polygon-overlap 0.70 of footprint; complex evolved house, elements laid to outline. Chosen d0275b5d-e6d0-4476-bfd5-a6f165b0794c v4 score 20.9, dist 42.3 m,
area 214.6 m2. Anchor = footprint ring vertex-mean (-116.94939785714284, 46.57760471428571),
never the NRHP point (-116.9491685667775, 46.578050646083526).
footprintProblem: unsure-match

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 6.4 m / total 9.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.93, 0.91, 1], roof [0.42, 0.38, 0.34, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Original 14x22ft wing inset at documented size, boxed bays rebuilt grounded with hood roofs and paired windows (not white slabs), porch deck/columns/deck-roof and second-story porch all seated with rails, cupola seated on roof, remainder of unsure-match ranch outline demoted to low plinth. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: unsure-match. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Match 42.3m away in multi-building ranch; bays are white slabs and porch/stair parts float
footprintProblem: unsure-match
Final scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: Boxed bays, porches and cupola now grounded/seated in the complex T massing, but walls read grey patterned vs white clapboard and match 42.3m away remains unproven
footprintProblem: unsure-match
