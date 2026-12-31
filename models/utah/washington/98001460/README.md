---
nrhp_ref: 98001460
name: Santa Clara Tithing Company
state: utah
county: washington
city: Santa Clara
address: 3105 Santa Clara Dr.
gers_id: ffd84317-fadb-4baa-b5ea-bb4538ce619a
overture_version: 1
status: finished
lon: -113.65565903
lat: 37.13273235
eave_height_m: 3.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001460.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001460.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001460
anchor:
  lon: -113.65565903
  lat: 37.13273235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000b15307d4f6695cc03134e895fc9042407c71f3d7f5695cc04f7ba587fc9042401736b9cef5695cc0d72a6629fe90424082b861caf6695cc0b9e3a837fe904240b15307d4f6695cc03134e895fc904240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 98001460 — Santa Clara Tithing Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

c.1902 one-story sandstone/limestone granary raised foundation, corrugated metal gable roof, 18x20 ft two levels, lower below grade stairwell south, single upper window south, basement windows E/W, upper door east ~2 ft above grade. Photo p.1 viewed (stone gable).

## Match decision

Name exact, 1.8 m, score 88.2, 29 m2 (documented 18x20 ft=33 m2). Accepted. Duplicate candidate for Leavitt rejected there by named reassignment.
Anchor = footprint ring vertex-mean (-113.65565903, 37.13273235),
never the NRHP point [-113.65569346799998, 37.13277324400008]. Footprint 29.4 m2,
dist 1.8 m, score 88.2, name Santa Clara Tithing Company.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.2 m, total 5.2 m (documented stories/photo
proportions; Overture height None).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 4/3.5/3.5/4/4.5 = 3.90
Verdict: PASS
Largest discrepancy: Lower/below-grade level and E/W basement windows only hinted by raised base.
footprintProblem: none
Regression check: Stone gable + grey corrugated-metal palette correct; sparse openings match granary; steps grounded, nothing floating.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar; name-exact footprint near documented 18x20 ft.
