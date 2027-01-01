---
nrhp_ref: 91000360
name: St. George Social Hall
state: utah
county: washington
city: St. George
address: 212 N. Main St.
gers_id: 8a3c020f-6805-4fa3-b955-305ab2208334
overture_version: 2
status: finished
lon: -113.58286663
lat: 37.11180446
eave_height_m: 5.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000360
anchor:
  lon: -113.58286663
  lat: 37.11180446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000009000000dec1f4624d655cc00c65975e518e4240dd42572250655cc071a0d167518e42409060f42650655cc043cc800e4e8e42401a6778584d655cc049d16f044e8e42400e46915a4d655cc0d38ca08c4c8e424062612de34b655cc0560f98874c8e424092e5c9da4b655cc0a699ee75528e4240b54247614d655cc02317f77a528e4240dec1f4624d655cc00c65975e518e4240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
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

# 91000360 — St. George Social Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

T-shaped, stone foundation, gable roofs, adobe/stucco walls; basement wine cellar exposed S with central door flanked by windows, sandstone/basalt; upper story pair windows S, central door between two windows N; large western wing wider (35 vs 23 ft) slightly higher roof same pitch, stepped gable parapet W facade, wood shingles. Historic photo p.1 viewed (stepped parapet, T massing).

## Match decision

Point-in-footprint, score 90, 332 m2 T-shaped trace at 212 N Main; adjacent named Opera House rejected as separate building. Accepted.
Anchor = footprint ring vertex-mean (-113.58286663, 37.11180446),
never the NRHP point [-113.58294630299997, 37.11185239100007]. Footprint 332.0 m2,
dist 0.0 m, score 90.0, name None.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 5.2 m, total 9.2 m (documented stories/photo
proportions; Overture height 7.031387805938721).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/3.5/3/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: Stepped gable parapet exaggerated into deep zigzag fins above west roof vs photo's shallow steps.
footprintProblem: none
Regression check: T-massing and two-level window rhythm regular both azimuths; parapet silhouette overscaled but documented feature; no floating geometry beyond parapet steps.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar: mean >=3.5, no category <3, footprint point-in T trace.
