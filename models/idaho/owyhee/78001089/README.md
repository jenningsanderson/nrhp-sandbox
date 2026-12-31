---
nrhp_ref: '78001089'
name: Poison Creek Stage Station
state: idaho
county: owyhee
city: Homedale
address: S of Homedale off Jump Creek Rd.
gers_id: 647b3711-6d46-454a-bb4e-a81615452244
overture_version: 2
status: finished
held_reason: null
lon: -116.9382654
lat: 43.50223545
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001089
sculpt: sculpt.py
anchor:
  lon: -116.9382654
  lat: 43.50223545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bdb156a30d3c5dc0f7f2f1bf4bc04540a555e35b0e3c5dc0ede016e247c04540364a4d710b3c5dc071f37cbc46c045404ea6c0b80a3c5dc04b81bba24ac04540bdb156a30d3c5dc0f7f2f1bf4bc04540
  bbox:
  - -116.9383773803711
  - 43.50215530395508
  - -116.93814086914062
  - 43.50231170654297
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 78001089 — Poison Creek Stage Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; station complex, main house only modelled. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1913 two-story sandstone main house (station complex also barn/root cellars/schoolhouse/coop/outhouse, not modelled), hipped roof, shuttered front windows, stone porch with 1930s timber railing/balcony. Photo from southeast viewed: stone walls, wide eaves, front balcony over porch, chimney.

## Match decision

Chosen GERS `647b3711-6d46-454a-bb4e-a81615452244` v2, true dist 2.3 m,
area 203.0 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest footprint 2.3 m, 203.0 m2, 14.9x13.5 m rotated rectangle fits main house; only candidate within 600 m. Complex flagged: matched building is main house only.
Note: supplied idaho-matches.json scores/distances contain a scaling bug
(scaled outline vs origin; point-in flags ~120 m east of NRHP points), so
distances/identity here were recomputed from Overture 2026-12-16.0 outlines
in the tranche cache against the NRHP point, name and nomination dimensions.
Anchor = footprint ring vertex-mean (-116.938265400, 43.502235450), never the NRHP point
(-116.93826583599997, 43.50215023700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.9×13.7 m envelope on footprint axes
   (u at -15.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (HELD round, tranche1-3)

Stone porch/balcony thickened and supported on five timber posts with front/return timber rails; paired shutters added to all five front windows; steps moved to porch front. Side/rear windows remain inferred regular rhythm, undocumented. Identity: main house only, station complex unmodelled (cap remains).
`rounds/stage-5.gltf` = `candidate.gltf` (verified run of clean `sculpt.py`).
Awaiting re-judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# Judge review — 78001089 Poison Creek Stage Station

Independent critical judge (did not sculpt this model). Render of
`candidate.gltf` inspected against nomination Section 7 text and Photos
PDF sheets in the tranche cache; identity checked against `rematch.json`
true distances (recomputed from Overture outlines, not the scaled
idaho-matches.json). Regression/detail pass: window regularity, bay
rhythm and silhouette details checked against text+photos; unseen
elevations are undocumented, not credited as verified.

Scores: massing=3.5 openings=3.0 features=3.0 materials=3.5 footprint=4.0 mean=3.40
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Front balcony/porch reads as a thin floating slab over a dark deck, not the stone porch with timber railing in the southeast photo; shuttered front windows are unshuttered in the model.
footprintProblem: none

Identity: Nearest footprint 2.3 m, 203.0 m2, only candidate within 600 m (rematch.json); identity sound for main house only, station complex (barn/cellars/schoolhouse/coop) unmodelled and flagged.

Notes: Hipped roof, two-storey stone massing and chimney silhouette match photo. Openings are regular but side/rear 2x2 grids are inferred regularity, not documented; unseen elevations undocumented. Ashlar/stone palette plausible.

Fixes for next round: Thicken/support balcony, add shutters, document or soften invented side/rear windows.

Pass bar: mean >=3.5, no category <3, footprint >=3. Ship everything
with quality noted either way; a held verdict triggers another round,
not exclusion.

## Independent re-judge (stage-5, tranche1-3)
Render (4 azimuths, candidate.gltf = rounds/stage-5.gltf verified) vs Section 7 + nomination photos; stage-3 regression/orientation check done. Scores massing/openings/features/materials/footprint.
Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.60
Verdict: PASS
Largest discrepancy: Smooth uniform walls do not read as coursed sandstone and side/rear window rhythm is inferred; station complex remains unmodelled (main house only). Porch/balcony now supported with rails and front shutters present, no regression vs stage-3.
footprintProblem: none
