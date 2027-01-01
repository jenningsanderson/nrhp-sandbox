---
nrhp_ref: 93001577
name: Santa Clara Relief Society House
state: utah
county: washington
city: Santa Clara
address: Approximately 3036 W. Santa Clara Dr.
gers_id: d296a0e5-0753-4579-9545-78773004d9b9
overture_version: 4
status: finished
lon: -113.65370985
lat: 37.13309615
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001577
anchor:
  lon: -113.65370985
  lat: 37.13309615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000b60f79cbd5695cc0d21a834e08914240c23060c9d5695cc01360fd440a914240a45934f8d6695cc0665e58480a91424098384dfad6695cc02519de5108914240b60f79cbd5695cc0d21a834e08914240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: ea8f6149-2df3-4c82-b2e6-053a9bb5b156
  rejudge_agent: 03026fe3-419f-4083-b4d4-f46160b79ded
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 93001577 — Santa Clara Relief Society House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

1908 hall 20x25 ft narrow entry south, unique masonry false front round top concealing gable, corbelled parapet dentils, recessed sign panel, reddish-brown brick stuccoed, south door segmental arch transom window each side, west two windows, east one, north none, steep gable wood shingles, chimney north ridge end. Photo p.1 viewed (round false front).

## Match decision

Point-in, name exact, score 115, 42 m2 (documented 20x25 ft=46 m2). Accepted.
Anchor = footprint ring vertex-mean (-113.65370985, 37.13309615),
never the NRHP point [-113.65367849699999, 37.133088763000046]. Footprint 42.4 m2,
dist 0.0 m, score 115.0, name Santa Clara Relief Society House.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 3.8 m, total 7.0 m (documented stories/photo
proportions; Overture height 4.074999809265137).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix round

round-top false front rebuilt as smooth solid round profile (triangulated, no crenellation/slats), dentil row and recessed sign panel, transom over door, chimney to scale; documented blank north elevation kept. `rounds/stage-5.gltf` = candidate, byte-identical; rendered two azimuths and regression-checked (regular windows, silhouette details, no floating/overlapping openings).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3/3.5/2.5/3.5/4.5 = 3.40
Verdict: HELD
Largest discrepancy: Signature round-top masonry false front rendered as stepped/crenellated parapet; chimney oversized. The one unique feature is wrong in silhouette.
footprintProblem: none
Regression check: Arched door/window rhythm regular; false-front steps are geometry, not artifact, and contradict photo's smooth round top.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Features <3; exact-name footprint cannot compensate.

## Re-judge (stage 5)
Method: independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at az0/90/180/270 and rounds/stage-3.gltf at az0 for regression (painter renderer; bowtie/X window marks distinguished from geometry where other azimuths show rectangles), compared cache-wa2 Photos p.1 + Section 7 text and existing JUDGE.md; materials scored from glTF baseColorFactor palette.
Re-judge scores: 3.5/3.5/3.5/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Round-top false front outline is now smooth but its face triangulation reads slatted at az0 and dentil/sign-panel detail is weak; chimney still slightly prominent.
footprintProblem: none
Regression check: Stage 5 vs 3: stepped/crenellated parapet replaced by smooth round profile (outline verified az0/180; internal lines are triangulation/painter artifact, not crenellation), transom over door, chimney reduced, blank north elevation kept; arched openings regular.
Justification: Mean>=3.5, no category<3, footprint>=3; not identity-held, so PASS.
