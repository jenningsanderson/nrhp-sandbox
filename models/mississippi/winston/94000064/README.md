---
nrhp_ref: 94000064
name: Smyth, Benjamin Franklin, House
state: mississippi
county: winston
city: Louisville
address: 207 Smyth Rd.
gers_id: b84aaf90-c1ac-4d8a-beeb-fac4e110a884
overture_version: 4
status: finished
held_reason: null
lon: -89.0742415
lat: 33.0975353
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000064
sculpt: sculpt.py
anchor:
  lon: -89.0742415
  lat: 33.0975353
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000032269dcc04456c0e93697d17e8c404080b67af3c04456c085775ecf7c8c4040b4363234c34456c0ae5230197d8c404025c1655fc34456c0e62fe35c798c404009cecfc3bf4456c0152a49e8788c404015d8adafbf4456c0b549eaa97a8c4040f2d65471be4456c0cd5da6817a8c404081632a58be4456c055c5afb37c8c4040a4648396bf4456c03db1f3db7c8c40401baf8a81bf4456c0ad4cf8a57e8c4040032269dcc04456c0e93697d17e8c4040
  bbox:
  - -89.0744246
  - 33.0974398
  - -89.0741177
  - 33.0976202
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000064 — Smyth, Benjamin Franklin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Hall-and-parlor weatherboard house enlarged with frame addition, side-gable roof, exterior shouldered brick end chimneys, west main facade four bays (central paired single-leaf doors, outer paired 3/1 sash), full gallery with brick deck, balustrade and box columns under shed roof, rear porch/carport. Photos 1-2 viewed.

## Match decision

Chosen GERS `b84aaf90-c1ac-4d8a-beeb-fac4e110a884` v4. score 30.0 polygon-overlap, only substantial footprint inside nominated parcel, area 366.8 m2 incl rear addition/carport; flagged complex.
Anchor = footprint ring vertex-mean (-89.0742415, 33.0975353), never the NRHP point
(-89.0732660702078, 33.09778464999744).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 6, 17, 10, 4.2, 'gable_u'), (3, -7, 12, 12, 3.6, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (180 deg from east).
2. Openings/features: 4 front bays, 3 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=gallery, chimneys=[(-8.8, 6, 7.4), (8.8, 6, 7.4)], extras=['rail'];
   bands/sign/lettering simplified as noted.

Heights eave 4.2 m / total 7.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: rear addition joined to the main block and fenestrated, gallery opened so the four-bay facade with paired doors and paired 3/1 sash reads, loft windows, full-height shouldered chimneys.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
