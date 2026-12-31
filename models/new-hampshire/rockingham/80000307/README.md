---
nrhp_ref: 80000307
name: Town House (Deerfield Town Hall)
state: new-hampshire
county: rockingham
city: Deerfield
address: Old Centre Rd.
gers_id: 87e64114-e0c3-48e5-a7f3-be2029e70dc1
overture_version: 3
status: finished
held_reason: null
lon: -71.243234175
lat: 43.1331408
eave_height_m: 7.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000307
sculpt: sculpt.py
anchor:
  lon: -71.243234175
  lat: 43.1331408
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000b35f91c8ecf51c0c326d7b90e914540e652a6e290cf51c0ec2983b410914540af64220093cf51c02ad0dd640a9145408544358092cf51c0cb3d6e090a91454044dfddca92cf51c0baec212b09914540c206fafa90cf51c01452c8df07914540036c51b090cf51c025a314be08914540d446753a90cf51c002cd316a089145400b35f91c8ecf51c0c326d7b90e914540
  bbox:
  - -71.2433472
  - 43.1330528
  - -71.2430489
  - 43.1333223
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000307 — Town House (Deerfield Town Hall)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge; identity confident. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1856 Greek Revival 2.5-story clapboard town hall, granite foundation, gable-end facade three matching Doric-pilastered entrances with windows above, round louvered vent in pediment tympanum, corner pilasters + full entablature, four-bay sides 8/8 sash with blinds, two chimneys set back 4ft from facade through roof slopes. Photo 1 viewed (facade + side).

## Match decision

Chosen 87e64114 v3 score57.1 dist7.9m area391.6 name 'Old Deerfield Town Hall' - confident. Footprint 15.3x27.1m vs nominated ~44x71ft; modelled footprint-rooted, front platform strip as entrance terrace.
Anchor = footprint ring vertex-mean (-71.2432342, 43.1331408), never the NRHP point
(-71.24298328599997, 43.133196499000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination/photos (u at -26.2°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/vents as documented; lettering not modelled.

Eave 7.6m/total 11.6m 2.5 stories tall sash from photo; Overture height 6.64m below eave, not used. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (addressing judge largest discrepancy)

Model shrunk/reconciled to nominated ~44x71ft (13.4x21.6m) inside the 15.3x27.1m footprint; oversized entrance terrace slab removed (small entrance steps instead); four bays of tall 8/8 side sash restored with dark blinds flanking each window; chimneys set back 4ft from facade. Judge 3/2/3/4/2=2.8 HELD, too-big footprint.

## Judge reviews

# Judge review — 80000307 Town House (Deerfield Town Hall)
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Shrink/reconcile the model to the nominated ~44x71ft plan instead of the 15.3x27.1m footprint and restore tall shuttered side windows.
footprintProblem: too-big
Gable-end facade with three entrances, round tympanum vent, corner pilasters and two chimneys set back from the facade match the text/photos.
Side elevations read as a long blank wall with small windows; documented four bays of tall 8/8 sash with blinds are not legible at this length.
Entrance terrace is an oversized dark slab not in the nomination.
Footprint area/length substantially exceed 44x71ft, so footprint fit fails despite confident name match; white clapboard/dark roof are correct.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Model sits inside a larger 15.3x27.1m footprint; sign board zone is unverified
footprintProblem: too-big
Improvement vs prior 2.8: reconciled to nominated ~44x71ft, oversized terrace slab removed for entrance steps, four bays of tall 8/8 side sash with dark blinds restored both sides.
Three entrances, round tympanum vent, corner pilasters/entablature and chimneys set back 4ft retained; window rhythm regular, no regression.
White clapboard/dark roof correct; too-big footprint flagged despite confident identity.
