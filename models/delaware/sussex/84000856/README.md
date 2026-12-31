---
nrhp_ref: '84000856'
name: Old Bridgeville Fire House
state: delaware
county: sussex
city: Bridgeville
address: 102 William St.
gers_id: 462618aa-114f-423a-9fb6-5110415bd4dc
overture_version: 2
status: finished
lon: -75.6011852
lat: 38.74293715
eave_height_m: 6.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000856.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000856.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000856
anchor:
  lon: -75.6011852
  lat: 38.74293715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f2f4a51279e652c02efaaf181a5f434062bebc007be652c00539831a195f43407a7654907ae652c095415a08175f43400aad3da278e652c0be028706185f4340f2f4a51279e652c02efaaf181a5f4340
  bbox:
  - -75.6012575
  - 38.7428904
  - -75.6011129
  - 38.7429839
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: c8933a37-5816-42f2-8fb5-244dc90ef888
  judge_agent: 90ed14ce-d5d2-47a7-b9ee-fb05cd128dd4
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000856 — Old Bridgeville Fire House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos p.1 (view from northeast) viewed. 1911, 25x35 ft, two-story gable-roofed rock-faced warm-gray concrete brick, corner pilasters, segmentally arched openings, circular-arched attic windows in gable ends, molded box cornices, cupola-bell tower astride roof near front; front pair of wide hinged paneled garage doors (widened 1923) + small side doorway; second floor two windows front/rear, three each side.

## Match decision

REASSIGNED outside candidate list. Top candidate cedbd5d0 (Parsell Hardesty Chapel, 529 m2, score 39.8) and candidate ef6c243b (194 m2 house) rejected on name/size: neither can be a 25x35 ft (81 m2) fire house. NRHP point is ~190 m SW of the building. Chosen footprint 462618aa at the museum address coordinates (38.74299,-75.601122) measures 10.6x7.3 m = 35x24 ft, matching the nomination dimensions almost exactly; identity confident.
Chosen GERS 462618aa-114f-423a-9fb6-5110415bd4dc v2, score None, dist None m, area 77.4 m2,
Overture height 3.8870649337768555, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['address/coords + 25x35ft dimensions']. NRHP point [-75.60258229999994, 38.74164657600005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6011852, 38.74293715), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Rectangular box u-3.65..3.65 (width) v-5.3..5.3 (depth, front NE v+), gable ridge along v, front garage+pedestrian doors, arched windows, corner pilasters, cupola near front, rear chimney.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/brackets/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.4 m, total 11.0 m. Eave 6.4/ridge 8.8 m, cupola top 11.0 m from Photo 1 proportions (two stories + attic gable + bell cupola); Overture height 3.89 m is below eave, not used.
Uncertainties: Footprint is a clean rectangle; cupola/chimney heights from photo proportions. Anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 84000856 Old Bridgeville Fire House (independent judge, did not sculpt)
Final scores: 4.0/4.0/3.5/4.0/4.5 = 4.0
Verdict: PASS
Largest discrepancy: Corner pilasters and molded box cornices are only weakly expressed, so walls read plainer than the rock-faced concrete-brick photo.
footprintProblem: none
Justification: Massing/roof 4.0 — compact two-story gable block with cupola-bell tower astride roof near front, matching Photo 1 silhouette. Openings/bays 4.0 — front wide garage doors + pedestrian door, two second-floor windows front/rear, three per side, arched attic windows in both gable ends, regular rhythm. Features 3.5 — open cupola with pyramidal cap and rear chimney present; pilaster/cornice detail thin. Materials/color 4.0 — warm-gray brick texture, dark roof. Footprint fit 4.5 — 10.6x7.3 m footprint matches nomination 25x35 ft almost exactly.
Identity: Confident despite reassignment outside candidate list — address coordinates plus exact 25x35 ft dimensions; rejected candidates are a chapel and a house, NRHP point ~190 m off is a locator error, not wrong building.
