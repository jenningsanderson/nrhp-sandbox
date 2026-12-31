---
nrhp_ref: '82000356'
name: Bruneau Episcopal Church
state: idaho
county: owyhee
city: Bruneau
address: Off ID 51
gers_id: 87f44b3d-b526-40cd-92c7-97fc090ff768
overture_version: 5
status: finished
held_reason: null
lon: -115.7985722
lat: 42.8805992
eave_height_m: 3.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000356
sculpt: sculpt.py
anchor:
  lon: -115.7985722
  lat: 42.8805992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046c950ba19f35cc001f676f0b8704540d3d050ed1df35cc02a4712ceb87045400e76d4e21df35cc03eec8502b6704540826ed4af19f35cc0149bea24b670454046c950ba19f35cc001f676f0b8704540
  bbox:
  - -115.79871368408203
  - 42.88055419921875
  - -115.7984390258789
  - 42.880645751953125
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000356 — Bruneau Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint wider/longer than nave, modelled inset. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1911 shiplap frame Gothic Revival church, rectangular nave, enclosed sacristy, front-facing gabled roof, outset gable-roofed porch/belfry entry tower with open belfry, four lancet windows each nave side, one lancet each side of porch, triangular light over double doors, small cross on main ridge. Photo from south-southeast viewed.

## Match decision

Chosen GERS `87f44b3d-b526-40cd-92c7-97fc090ff768` v5, true dist 1.5 m,
area 198.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 1.5 m, 198.4 m2, 21.1x9.9 m E-W; length includes porch/belfry west and sacristy east, wider than nave so nave modelled inset. Next candidate 52.4 m2 at 4.7 m rejected as fragment/neighbour, not the 4-lancet nave.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-115.798572200, 42.880599200), never the NRHP point
(-115.79849781299998, 42.88065646800004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.1×9.9 m envelope on footprint axes
   (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.7 m / total 7.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Open belfry stage built between enclosed porch and belfry gable (floor, corner posts, rails on three sides, top plate; no bell, per text); sacristy shrunk; bisected triangular light replaces gothic approximation over double doors. Identity sound, nave inset in wider footprint (cap remains).
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# Judge review — 82000356 Bruneau Episcopal Church

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.0 features=3.0 materials=4.0 footprint=3.5 mean=3.40
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Open belfry stage is missing: belfry roof floats over the enclosed porch with no open, railed belfry between porch roof and gable, the church's identity feature in Section 7 and the south-southeast photo.
footprintProblem: none

Identity: Nearest footprint 1.5 m, 198.4 m2; 52.4 m2 fragment at 4.7 m correctly rejected. Footprint wider than nave, nave inset - identity sound, fit inset.

Notes: Steep nave gable, four lancets per side, sacristy and ridge cross present; lancets regular. Sacristy is boxy/oversize vs photo and porch triangular light is approximated by a gothic window. White shiplap palette correct.

Fixes for next round: Build open belfry stage with posts/rail, shrink sacristy, triangular light over double doors.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Open belfry now present but its front reads panelled/railed rather than fully open and the bisected triangular light barely reads over the doors; rear sacristy shed roof is approximate. Four lancets/side correct, no regression.
footprintProblem: none
