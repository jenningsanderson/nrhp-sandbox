---
nrhp_ref: '72000280'
name: Town Point
state: delaware
county: kent
city: Dover
address: Kitts Hummock Rd.
gers_id: 6916ee3e-a1f3-462b-9cb5-90c950462a9a
overture_version: 1
status: finished
lon: -75.42857925
lat: 39.081469575
eave_height_m: 6.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000280
anchor:
  lon: -75.42857925
  lat: 39.081469575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000095c0d3f6edb52c0c08cce9e708a4340200e6d5b6fdb52c05c0f15996f8a434039e345706ddb52c0821145926a8a43402231e6536cdb52c052cf27976b8a4340095c0d3f6edb52c0c08cce9e708a4340
  bbox:
  - -75.4286717
  - 39.0813773
  - -75.4284868
  - 39.0815619
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.1
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: f90b8faf-38c8-410f-81cb-2cd05c0abb90
  judge_agent: f362d1f6-06de-473e-bec6-497970d28e1f
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000280 — Town Point

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1-8 viewed. Sec.7: built in three phases - two-room central-hall main portion, one-room kitchen, frame second story covering both; first portion three-bay brick with basement, stepped water tables, brick gables covered by second-story clapboards; one-story kitchen added to east end extending it by two bays; five-bay frame second story built early 19th c. with frame stoop on main north doorway and 6-over-6 sash; outside bulkhead cellar stair on north wall; three chimney stacks. Photos: brick ground floor, dark weathered clapboard upper floor and gables, five bays, two front doors, arched basement windows, three chimneys.

MATCH: Only candidate, score 36.2, dist 3.8 m, area 134.5 m2, 19.7x6.8 m rectangle - size/bay rhythm fit the five-bay house (kitchen bays at the nominal-east/SE end). Front (south) facade modelled on the SW long side per Photo p.1 caption (view from southwest). Anchor unverified.

Identity confidence: probable (sole candidate, size/bays fit). Chosen GERS 6916ee3e-a1f3-462b-9cb5-90c950462a9a v1,
score 36.2, dist 3.8 m, area 134.5 m2,
Overture height None, sources ['OpenStreetMap'], name None,
evidence ['dist 3.8m']. NRHP point [-75.42845294599994, 39.08143115900003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.42857925, 39.081469575), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.0 m, total 8.3 m. Brick first story to 3.2 m, frame second story eave 6.0 m, ridge 8.3 m from Photos pp.1,3 proportions (five-bay, 19.7 m long footprint). No Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 72000280 Town Point (KJ6, independent, did not sculpt)

Final scores: 4.5/4.0/3.5/4.0/4.5 = 4.1
Verdict: PASS
Largest discrepancy: Gable ends get a ground-floor window each, whereas the photo east gable is essentially blank brick below a small attic opening.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Long five-bay two-story form matches Photos/Text closely: brick first story, dark clapboard frame second story and gables, two front doors, regular upper sash rhythm, arched basement windows, water-table bands, three chimney stacks, north stoop and bulkhead. Minor deductions for invented gable windows and simplified sash/shutter detail. Plain 19.7x6.8 m rectangle fits the documented 3-bay main + 2-bay kitchen extension well.
Identity: Probable — sole candidate, 3.8 m, size/bay rhythm converge; no name match, but no competing building. Regularity check: bays evenly spaced, no irregular/regression openings; silhouette (low gable, three stacks) correct.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
