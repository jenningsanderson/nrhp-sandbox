---
nrhp_ref: '01001302'
name: Hotel Rietmann
state: idaho
county: latah
city: Troy
address: 525 and 529 S. Main St.
gers_id: 894ec215-4eed-4634-8e38-93a0c1798db9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.76704015555555
lat: 46.7341106
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001302
sculpt: sculpt.py
anchor:
  lon: -116.76704015555555
  lat: 46.7341106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000005813a8a18315dc0a16a4f24f35d4740f6e2d58313315dc03f92edd7f85d47407800d58915315dc002261532fc5d4740360b0ff516315dc08cb33396fa5d4740bfc3a34316315dc07a06c36ff95d47402f76b11f18315dc0a5d35f54f75d474041295ab917315dc0a0e815aaf65d4740230a777819315dc077e569aff45d474005813a8a18315dc0a16a4f24f35d4740
  bbox:
  - -116.7671796
  - 46.7339826
  - -116.7668161
  - 46.7342589
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001302 — Hotel Rietmann

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-6 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

1898 two-story flat-roofed brick Commercial/Romanesque hotel filling two 25x100ft lots, rectangular with full-width shed-roofed rear addition, Main Street facade four unequal bays divided by five brick pilasters with corbeled capitals, northern bay recessed storefront with transomed windows, eight large second-floor windows with three-row rowlock arches and continuous header course, rowlock sills, corbeled cornice/parapet, narrow hotel-entrance section with signboard pushing cornice up, Sixth Street facade four larger bays five pilasters many infilled openings, rear section added 1901-05 plainer lower parapet. Photo 1 of 5.

## Match decision

point-in-footprint score90 area305.7m2; rotated outline 30.5x15.5m matches two-lot depth, merged rear addition included. Chosen 894ec215-4eed-4634-8e38-93a0c1798db9 v1 score 90.0, dist 0.0 m,
area 305.7 m2. Anchor = footprint ring vertex-mean (-116.76704015555555, 46.7341106),
never the NRHP point (-116.76710351499997, 46.734041586000046).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 38 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 7.4 m / total 8.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.78, 0.58, 0.44, 1], roof [0.42, 0.4, 0.38, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Flat parapeted roof rebuilt as roof-coloured flat slab inside thin parapet walls (was huge sloped brick-textured plane), rear shed addition roof-coloured with lower parapet, facade lightened to light fire-brick, signboard section raised above cornice. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: none. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Stage-6 fix (judge defects)

Second-floor windows rebuilt large and rectangular (1.45 m wide, 4.3-6.9 m, plain sash dark glazing, proud of wall) on Main and Sixth Street facades, replacing small arches; continuous rowlock header course and rowlock sills added. Pilasters widened and made prouder with corbeled capitals and bases on both street facades; cornice rebuilt as two-tier corbeled band. Rear no longer blank: rear-section upper windows, lower windows and rear door, plus west-end windows both floors. Nothing floating (all openings/bands embedded in walls). FOOTPRINTS/anchor (ring vertex-mean incl. closing vertex) unchanged; footprintProblem: none. Candidate = `rounds/stage-6.gltf` (byte-identical, render-verified front/rear vs stage-5, no regression); status remains held pending re-judge.

## Judge reviews

Scores: 2/3/2.5/2/3 = 2.50
Verdict: HELD
Largest discrepancy: Flat parapeted roof modelled as huge sloped dark-brick plane; light brick facade too dark
footprintProblem: none
Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Flat parapeted roof and light brick fixed, but second-floor windows are small arches vs large rectangular photo windows and pilasters/cornice/signboard barely read; rear blank
footprintProblem: none
Final scores: 3.5/3.5/3/3/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Stage-6 large rectangular upper windows, prouder pilasters/cornice and rear openings improve on stage-5 with no regression, but signature dark wavy header/belt courses curving over windows, corbeled cornice/pilaster relief, dark base and ground-floor storefronts/awnings barely read against photos
footprintProblem: none
