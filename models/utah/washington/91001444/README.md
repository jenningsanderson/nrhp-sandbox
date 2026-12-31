---
nrhp_ref: 91001444
name: Hurricane Library--City Hall
state: utah
county: washington
city: Hurricane
address: 35 W. State St.
gers_id: d86de6bc-6f82-4b3d-9028-eca929f3fa55
overture_version: 2
status: finished
lon: -113.28887882
lat: 37.17633375
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001444
anchor:
  lon: -113.28887882
  lat: 37.17633375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 01030000000100000005000000d7cba5a77e525cc02d1cad0f90964240f7d9b7497b525cc0458c8d2f9096424020706e5d7b525cc01f1acc1594964240d7cba5a77e525cc01f1acc1594964240d7cba5a77e525cc02d1cad0f90964240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 91001444 — Hurricane Library--City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

1938-40 one-story sandstone, raised basement, concrete foundation, hipped roof, large multi-pane metal sash, symmetrical facade central door flanked by pair large windows, basement door under concrete porch, stairs. Photo p.1 viewed.

## Match decision

6.7 m, score 33.3, named Hurricane Valley Pioneer Heritage Museum (reuse of Library/City Hall), 241 m2 at 35 W State. Accepted.
Anchor = footprint ring vertex-mean (-113.28887882, 37.17633375),
never the NRHP point [-113.28871547399996, 37.17630167100003]. Footprint 240.9 m2,
dist 6.7 m, score 33.3, name Hurricane Valley Pioneer Heritage Museum.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 4.6 m, total 7.4 m (documented stories/photo
proportions; Overture height 5.965377330780029).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 4/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: Entry door/stair partly obscured by canopy slab; basement level only hinted by raised base.
footprintProblem: none
Regression check: Hipped roof flat planes correct, symmetrical large-window rhythm regular, porch/canopy open not solid.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar on all categories; named-reuse footprint accepted.
