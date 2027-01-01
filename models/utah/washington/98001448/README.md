---
nrhp_ref: 98001448
name: Reber, Frederick and Anna Maria, House
state: utah
county: washington
city: Santa Clara
address: 2988-2990 Santa Clara Dr.
gers_id: 33edd241-ed2e-4d5c-a8cf-a16ce2028774
overture_version: 3
status: finished
lon: -113.65316095
lat: 37.1331816
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001448
anchor:
  lon: -113.65316095
  lat: 37.1331816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture (utah-matches.json / overture cache)
  footprint_wkb_hex: 010300000001000000050000004fed670cce695cc0dbde6e490e9142409dcfca07ce695cc0a290aee309914240cdb5c3bacc695cc0f58e09e7099142407fd360bfcc695cc02eddc94c0e9142404fed670cce695cc0dbde6e490e914240
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 337d1594-ebab-409d-ab7b-988e4e6a2ccc
  judge_agent: a627f5a3-4d00-4d65-ae85-26f3d4be617b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 98001448 — Reber, Frederick and Anna Maria, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Nomination Text Section 7 read; Photos PDF p.1 viewed.

## Evidence

c.1870s two-story stucco Greek Revival double-cell, stone foundation, asphalt gable roof, four-bay symmetrical south facade, two windows stacked each gabled end, 6/6 sash, two central front entries via covered concrete Bungalow porch battered columns flat roof/balcony, large central brick chimney, cornice boxed returns; 1.5-story cross-wing east, hipped addition rear. Photo p.1 viewed.

## Match decision

Named candidate score 48.8, 12 m, 105 m2. Accepted; additions east/rear within trace modelled as lower volumes.
Anchor = footprint ring vertex-mean (-113.65316095, 37.13318160),
never the NRHP point [-113.65322548099999, 37.13300879600007]. Footprint 104.5 m2,
dist 12.0 m, score 48.8, name Frederick and Anna Maria Reber House.
Identity not held.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: dense documented bay rhythm, doors, porch on
   columns where documented, signature features at full scale.
3. Materials/refinement: wall colour as baseColorFactor, dark-glass
   window accent, trim bands/water table, entry steps.

Heights: eave 6.0 m, total 9.4 m (documented stories/photo
proportions; Overture height 7.235317230224609).
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Judge reviews

# Judge review
Method: independent judge (did not sculpt); candidate.gltf rendered az0 + az180 (painter-sort; bowtie/X window marks treated as renderer artifacts where other azimuth/glTF shows rectangles), compared with cache-wa2 Photos p.1 + Section 7 evidence and README match decision; materials scored from glTF baseColorFactor palette.
Scores: 3.5/4/3.5/4/4 = 3.80
Verdict: PASS
Largest discrepancy: East 1.5-story cross-wing and rear hipped addition not clearly differentiated from main two-story block.
footprintProblem: none
Regression check: Four-bay stacked-window rhythm regular both azimuths; flat-roof Bungalow porch open on columns, flat roof stays flat.
Justification: Pass bar mean >=3.5, no category <3, footprint >=3 (category order massing/openings/features/materials/footprint-fit). Meets bar; named footprint accepted.
