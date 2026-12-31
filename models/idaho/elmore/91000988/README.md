---
nrhp_ref: '91000988'
name: Mountain Home High School
state: idaho
county: elmore
city: Mountain Home
address: 550 E. Jackson
gers_id: 58e68296-d0bb-4bd1-8f4d-6e99082d4e49
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.6884317
lat: 43.1335021
eave_height_m: 7.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000988
sculpt: sculpt.py
anchor:
  lon: -115.6884317
  lat: 43.1335021
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000062e41bc011ec5cc0642717be19914540ae16331d15ec5cc0410fb56d18914540f0dde68d13ec5cc022cdb3ed0f914540a4abcf3010ec5cc0d9a4ec3e119145408cc5257d10ec5cc0a31529de1291454024c5b6fb0bec5cc06db477a11491454006da1d520cec5cc000ca3a7716914540a7ee25e80aec5cc04243ff041791454000659d3b0bec5cc0ca20d2ca1891454094f029a50cec5cc088a70d3d18914540884270010dec5cc0342db1321a914540f142df8211ec5cc0ff4d39701891454062e41bc011ec5cc0642717be19914540
  bbox:
  - -115.6887887
  - 43.1332986
  - -115.6881657
  - 43.133612
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000988 — Mountain Home High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
footprint_problem: merged — historic portion modelled at documented scale inset, additions demoted.

## Evidence (Section 7 read; nomination photos viewed)

1926-27 Mountain Home High School: split-level T plan, classroom and entrance wings flat-roofed, shallow front gable delineating gymnasium, red combed brick, concrete stucco foundation, classroom windows 20-light (5x4), gym/entrance arched fanlight-like window over 24-light rectangular window, metal muntins, concrete sills, pilasters with concrete caps, exaggerated keystones, soldier-brick cornice/arch outlines. Photos viewed from north: gym gable front and arched-window side wing.

## Match decision

Top candidate score 108.9 point-in, named Bennett Mountain High School, 1007 m2 complex outline - merged with later school fabric; historic T core modelled inset/demoted additions (footprint_problem: merged). Rejected museum/library name-similar blocks 350-390 m away (museum GERS belongs to 78001061).
Anchor = footprint ring vertex-mean (-115.6884317, 43.1335021), never the NRHP point
(-115.68843379499998, 43.13356783300003). Chosen candidate score 108.9, dist 0.0 m,
area 1007.1 m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.75 'Bennett Mountain High School'"].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0x29.7 m block on footprint axes (u at 15°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.2 m / total 8.8 m from nomination form, documented dimensions
and photo proportion. Wall [0.56, 0.32, 0.24, 1], roof [0.42, 0.39, 0.36, 1], accent [0.84, 0.78, 0.68, 1], texture brick.
Gaps: Historic core extents within merged complex approximate; side additions shown low and plain. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-5 fix (2026-12-30): gym front gable = -v face (photo from north), classroom bar behind, T core inset in merged complex with low demoted additions separated at both ends; classroom windows in documented sets (north pairs, south triples, basement lights), gym/entrance fanlight arches over large rectangular windows with spandrels, pilasters with concrete caps, stucco foundation, plain dark sash; flat roofs recessed behind parapets with soldier-brick cornice instead of heavy slabs.
Rounds now include `rounds/stage-5.gltf` (= candidate).

## Judge reviews

# Independent judge — 91000988

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Historic T core extents inside the 1007 m2 merged school complex are approximate, classroom-wing windows are sparse/regularised, and flat roofs read as heavy slabs.
footprintProblem: merged

Shallow gym front gable, arched fanlight window over rectangular window, red combed brick, pilasters with concrete caps and soldier-brick cornice match the north photos.
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Gym roof renders steep/pyramidal rather than the photo's shallow front gable, demoted additions read as detached low blocks, and historic T-core extents inside the merged school complex are approximate.
footprintProblem: merged
