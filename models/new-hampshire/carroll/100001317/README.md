---
nrhp_ref: '100001317'
name: Conway Public Library
state: new-hampshire
county: carroll
city: Conway
address: 15 Greenwood Ave.
gers_id: dfb12ce8-0042-4448-b374-7d873cb2b907
overture_version: 2
status: finished
held_reason: null
lon: -71.117361025
lat: 43.9785414875
eave_height_m: 6.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001317
sculpt: sculpt.py
anchor:
  lon: -71.117361025
  lat: 43.9785414875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000061342bdb87c751c0baf369ba43fd454020178b9587c751c01b0e4b033ffd45408ef9cacd81c751c0333674b33ffd454029907ea081c751c01d00169e3cfd45401e92109b7ec751c07c9285f93cfd454066e2b1fa7ec751c0f553d27943fd454028733d1b83c751c0c012fefb42fd454087a9882e83c751c0902c054944fd454061342bdb87c751c0baf369ba43fd4540
  bbox:
  - -71.117667
  - 43.9784124
  - -71.1171024
  - 43.9786464
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001317 — Conway Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, HELD fix round).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+embedded photos (Photos PDF not digitized))

ca1900 Neo-Classical 1-story masonry library, brick on raised granite foundation, brownstone lintels/sills, north facade 3 irregular bays, projecting center bay with brownstone Ionic-column pedimented portico, arched recessed entry, copper clock tower (square quoin base, round clock faces, domed roof with gabled dormers, weathervane), east bay pedimented gable fanlight + tripartite window, west bay pair windows, hipped slate roof copper cornices/cresting/dormers, south 3-sided bay window. ca2003 east addition brick hipped roof cross-gable fanlight, flat hyphen connector south glass entrance. Embedded Photos pp32-34 viewed: red brick, green-patina copper tower.

## Match decision

confident: dfb12ce8-0042-4448-b374-7d873cb2b907 v2 score 115.0 dist 0.0m area 758.4m2 name=Conway Public Library evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Conway Public Library'"]. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.117361025, 43.9785414875), never the NRHP point [-71.11754199999996, 43.978549000000044].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.
5. Stage-5 fix (judge HELD 3.20, largest discrepancy: brown conical tower, missing addition cross-gable): tower shaft/roof recolored green-patina copper (ACCENT; clock faces now trim), cone replaced by stepped-profile domed roof with 4 gabled dormers, 2003 addition gained intersecting cross-gable with arch fanlight, portico now 4 regular Ionic columns with capitals. (Stage-5 note superseded at stage 6: glazing separated from patina.)

Heights eave 6.0 m / total 13.5 m. Eave 6.0m/total 13.5m clock tower from 1-story form + photos; ridge 8.6m.
Mapillary: not used — NPS text/photos sufficient.

6. Stage-6 fix (re-judge HELD 3.40, largest discrepancy: green-patina ACCENT also colors window glass): all glazing (windows, arch/fanlight, hyphen glass, dormer windows, entry door) moved to slate-grey roof material; ACCENT patina now only tower shaft/dome/dormer roofs, copper cornice band and new documented copper ridge cresting. Granite foundation band changed patina->trim; quoin strips added to tower-base bay. Addition still large in footprint (documented 2003 mass, not shrunk); footprintProblem complex remains noted.

## Judge reviews

# Judge review — 100001317 Conway Public Library
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Recolor tower to green-patina copper with domed (not conical) roof and restore east addition cross-gable
footprintProblem: complex
Brick original block, projecting center bay, clock discs and 2003 addition/hyphen are present and footprint identity is exact-name.
Tower roof is a brown cone, not green-patina domed copper with gabled dormers in embedded photos.
Addition dominates as a plain hip block without cross-gable fanlight; portico has two columns vs Ionic portico.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Green-patina ACCENT also colors window glass; separate copper from glazing
footprintProblem: complex
Domed green-patina tower with gabled dormers, addition cross-gable/fanlight and 4-column portico replace the brown cone/plain hip block.
Brick palette is in sculpt.py but addition still dominates and green glazing is a materials regression. Improvement +0.20 over prior 3.20, below pass bar.

## Re-judge after stage 6
Re-judge scores: 3/3/4/4/4 = 3.60
Verdict: PASS
Largest discrepancy: 2003 addition still plain and dominates the original block; south bay remains a rectangular approximation
footprintProblem: complex
Stage-6 fix verified in render/code: glazing and entry door are slate-grey, green patina is confined to tower/cornice/cresting, granite foundation and quoins added; materials 3->4.
No regression vs stage 3: domed tower replaces cone, windows stay regular, added cresting/quoins are documented. Improvement +0.20 over stage-5 mean 3.40, now above pass bar.
