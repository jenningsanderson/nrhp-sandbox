---
nrhp_ref: 88003438
name: Weber Stake Relief Society Building
state: utah
county: weber
city: Ogden
address: 2104 Lincoln Ave.
gers_id: 777f2422-339e-471a-83ce-5d80a54d8ed0
overture_version: 3
status: finished
lon: -111.97551983
lat: 41.22884809
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003438.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003438.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003438
anchor:
  lon: -111.97551983
  lat: 41.22884809
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000003f19e3c36cfe5bc0c2cbc28d4a9d4440f295404a6cfe5bc06fcd678a4a9d4440f89a2f406cfe5bc0c67c8a2d4e9d4440859f933971fe5bc0deec6a4d4e9d44407f9aa44371fe5bc027350fbb4a9d4440a38a2ce370fe5bc069f68ab84a9d44402b291ce670fe5bc075bee9a7499d4440852f021970fe5bc063810aa2499d4440fc90121670fe5bc0750069a44a9d4440c27e99396efe5bc05186aa984a9d44404b1d893c6efe5bc0bd84549b499d4440c8b7d2c66cfe5bc057491a92499d44403f19e3c36cfe5bc0c2cbc28d4a9d4440
  bbox:
  - -111.97567749023438
  - 41.22880172729492
  - -111.97535705566406
  - 41.22895812988281
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2e2a0acc-af86-4629-b690-cbd857830822
  judge_agent: b6c8ebfd-3a9f-4fd7-a530-cece8b1522ee
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 88003438 — Weber Stake Relief Society Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).
Section 7 read from nomination Text PDF (cache-ut16).

## Evidence

1902 Weber Stake Relief Society, Victorian Gothic brick: steeply pitched gable roof spanning main block, three pointed-arched windows principal facade (center largest) with segmental brick arches + diamond tracery transoms, rusticated stone coping raking eaves, slate tile gable infill, stepped-gable shadow line, side/rear rows segmental windows main+basement, pedimented rear gable, 1-story gabled entrance wing front of south side + rear extension, rusticated coping. Photo p.1: west gable front through trees, tall Gothic window.

## Match decision

Named candidate 'Daughters of the Utah Pioneers Museum' point-in score 90, 350 m2/27x17 m; Miles Goodyear Cabin trace south rejected (duplicate GERS of UT-12 71000866); accepted.
Anchor = footprint ring vertex-mean (-111.97551983, 41.22884809),
never the NRHP point [-111.97548699999999, 41.228897000000075]. Footprint 353 m2,
Overture version 3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Daughters of the Utah Pioneers Museum,
height 6.639262676239014, floors None. Duplicate-GERS check:
chosen GERS used by this model only in UT-16 and not in tranche-ut12.json
(asserted in generator); neighbouring duplicate/split traces noted above where relevant.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 10.6 m. Eave 6.8, steep gable ridge 10.6; Overture h 6.64 near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review - 88003438 Weber Stake Relief Society Building (UT-16, independent judge)

Independent judge (did not sculpt this model). Rendered candidate.gltf at
azimuths 45/225 (plus 135/315 where the front was edge-on), compared with
nomination Photos p.1 (cache-ut16) and Section 7 evidence in README.
Painter note: the flat renderer ignores the embedded wall texture and
shading, so cream panel colour and dark flat roof planes are renderer
artifacts, not geometry; materials scored from the glTF texture/palette
and documented materials. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Identity-held models stay HELD unless proven.

Scores (massing/openings/features/materials/footprint-fit):
Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Slate gable infill, stepped-gable shadow line and rusticated coping simplified; entrance wing plain
footprintProblem: none
Fix instructions: Add slate/stepped gable detail, diamond tracery, rusticated coping

Regression check: candidate = stage-3 (identical triangle count); stage1->2->3 added openings/features without removing massing. Window/bay regularity checked in az45/225 renders - no irregular overlapping openings beyond panelisation. Silhouette details checked against photo/Section 7 (see largest discrepancy).
