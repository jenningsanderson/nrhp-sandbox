---
nrhp_ref: 93000062
name: Leeds CCC Camp Historic District
state: utah
county: washington
city: Leeds
address: 96 W. Mulberry
gers_id: d8042a29-b32f-44bd-89e0-de6295319fa5
overture_version: 1
status: finished
lon: -113.36740855
lat: 37.23475012
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000062
anchor:
  lon: -113.36740855
  lat: 37.23475012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000b13ca30884575cc03a8b83f00d9e4240aa0606b584575cc0e8ee84a80c9e424099e6673483575cc0d72da7a90a9e42405e5b898a82575cc0c48e6be80b9e4240b13ca30884575cc03a8b83f00d9e4240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 93000062 — Leeds CCC Camp Historic District

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

Leeds CCC Camp Building 4: coursed rubble red-orange sandstone/concrete, concrete foundation, simple rectangle, faces SW door near center windows each side, casements 2x3 panes other sides, gabled roof (collapsed at nomination, modelled intact form), wood plank gable ends. District photo p.1 viewed (site panorama).

## Match decision

Score 39.7, 0.3 m, named Officers' Headquarters = Building 4 (commander HQ, 496 sf=46 m2; trace 59 m2). District: model matched building only, other 3 buildings/terraces flagged not modelled. Accepted.
Anchor = footprint ring vertex-mean (-113.36740855, 37.23475012),
never the NRHP point [-113.36746463399999, 37.23477477400007]. Footprint 59.1 m2,
dist 0.3 m, score 39.7, name Officers' Headquarters.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 2.9 m, total 4.6 m (documented stories/photo
proportions; Overture height None).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 4/3.5/3/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Roof modelled intact though collapsed at nomination (labelled); photo p.1 is site panorama, so facade check rests on Section 7.
footprintProblem: none
Regression check: Simple rectangle, regular 2-window ends and centered door rhythm; no floating features; district remainder correctly not modelled.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar; named Officers' Headquarters footprint, trace modestly larger than 496 sf.
