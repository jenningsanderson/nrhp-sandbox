---
nrhp_ref: 98001462
name: Hafen, Hans George, House
state: utah
county: washington
city: Santa Clara
address: 3003 Santa Clara Dr.
gers_id: 7330d325-94c4-4e6d-ad83-b4b772d10779
overture_version: 3
status: finished
lon: -113.6536472
lat: 37.1327
eave_height_m: 4.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001462.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001462.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001462
anchor:
  lon: -113.6536472
  lat: 37.1327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 0103000000010000000500000010470d5cd4695cc020cf2edffa90424010470d5cd4695cc0c05e61c1fd9042408c48145ad6695cc0c05e61c1fd9042408c48145ad6695cc020cf2edffa90424010470d5cd4695cc020cf2edffa904240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 98001462 — Hafen, Hans George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

c.1862 one-and-half-story Victorian Eclectic cross-wing, stone foundation, adobe stucco painted, smaller west wing original, cross wing 2.5 ft taller, wood bay window gable end cross wing, two north entrances covered concrete porch Tuscan+engaged columns, 6/6 sash original/cross wing, rear additions + frame upper room hipped wide eaves, cedar shake roof. Photo p.1 viewed (cross wing, porch, bay).

## Match decision

Named (Han George Hafen), 1.9 m, score 55.8, 105 m2. Accepted.
Anchor = footprint ring vertex-mean (-113.65364720, 37.13270000),
never the NRHP point [-113.65366276699996, 37.13263852700004]. Footprint 105.0 m2,
dist 1.9 m, score 55.8, name Han George Hafen House.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 4.0 m, total 8.0 m (documented stories/photo
proportions; Overture height 5.396014213562012).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3.5/4/4.5 = 3.80
Verdict: PASS
Largest discrepancy: Bay window on cross-wing gable end and rear frame upper room weak; one elevation blank.
footprintProblem: none
Regression check: Cross-wing height difference and open concrete porch on columns present; sash rhythm regular; stucco palette correct.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar; named footprint accepted.
