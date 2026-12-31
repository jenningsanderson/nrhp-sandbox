---
nrhp_ref: '76000575'
name: Brindley Farm
state: delaware
county: new_castle
city: Wilmington
address: W of Wilmington at Barley Mill Rd. and Kennett Pike
gers_id: 55ace96e-601e-4cdd-a602-cc0c97b26cb8
overture_version: 2
status: finished
lon: -75.5927038
lat: 39.770327433333335
eave_height_m: 6.4
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000575
anchor:
  lon: -75.5927038
  lat: 39.770327433333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000aa3f6777ede552c0afe364879de2434072480fe8f1e552c0e60297c79ae243401f4d501ef1e552c09b43adc497e24340bbe93b64efe552c0b8fafbd698e2434003829433efe552c0a6d7c11c98e2434003401537eee552c0ca09c9b898e24340452fa358eee552c05249f83999e24340e0cb8e9eece552c07000474c9ae24340aa3f6777ede552c0afe364879de24340
  bbox:
  - -75.5928898
  - 39.7702566
  - -75.5925671
  - 39.7704324
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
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

# 76000575 — Brindley Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'Crooked Billet is a five-bay, stone, two-and-a-half-story, eighteenth-century structure, with later rear wings and a modern side porch. A modern portico covers the central front door'; carriage house and bank barn are separate outbuildings (candidates 74c21f6b/064f4008 in polygon, NOT modelled - matched building only). Photo p.1 (east facade) viewed: five-bay stone front, two pedimented dormers, central pedimented portico, end chimney, glazed side porch at left.

## Match decision

Top candidate chosen: Overture name 'Crooked Billet' - the historic/common name of Brindley Farm per nomination photo form ('Brindley Farm / Crooked Billet') and Section 7 - point-in-footprint, polygon-overlap 1.00, score 120.0, dist 0.0 m, area 299.8 m2. Identity confident. Complex: carriage house/barn flagged, not modelled.

Chosen GERS 55ace96e-601e-4cdd-a602-cc0c97b26cb8 v2, score 120.0, dist 0.0 m,
area 299.8 m2, Overture height 5.232923984527588, name 'Crooked Billet',
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.59283446818085, 39.770350052816674] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5927038, 39.770327433333335), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Five-bay stone main section u-8..7 v-2.9..8.1 with steep gable, lower side wings to footprint ends, rear wing u-4.1..1.4 v-5.5..-2.9, glazed side porch on east wing front, central portico, two front dormers, end chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/dormers/porticos as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.1 m. Two-and-a-half-story main section eave 6.4 m, ridge 9.8 m, chimneys to 10.1 m from Photo p.1; Overture height 5.23 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

# Judge review — 76000575 Brindley Farm (tranche NJ10, separate critical judge)

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Side wings are full-depth and near main-block height, diluting the dominant five-bay stone main section seen in Photo p.1.
footprintProblem: none

Identity confidence: high — Overture name 'Crooked Billet' (the nomination's historic name), point-in-footprint, polygon overlap 1.00; carriage house/bank barn correctly excluded.

Justification: Massing/roof 3.5 — two-and-a-half-story main block with steep gable, lower side/rear wings and end chimneys; wings read too substantial and dormers are small against the roof. Openings/bays 4.0 — regular five-bay front over two floors with central door, wing windows in rhythm. Features 3.5 — central pedimented portico, two pedimented front dormers and glazed side porch all present, though porch/portico detailing is schematic. Materials/color 3.5 — stone texture/grey-brown palette with pale trim and dark roof matches the stone facade. Footprint fit 4.0 — footprint-rooted complex with outbuildings flagged not modelled.
