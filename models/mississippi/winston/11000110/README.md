---
nrhp_ref: 11000110
name: Baptist Church of Christ at Sardis
state: mississippi
county: winston
city: Louisville
address: Sardis Rd
gers_id: 881ae9a4-3f05-47d9-bfc4-1e260f87af09
overture_version: 4
status: finished
held_reason: null
lon: -88.8535021
lat: 33.0555277
eave_height_m: 4.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000110
sculpt: sculpt.py
anchor:
  lon: -88.8535021
  lat: 33.0555277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006d301eef9f3656c0a4f6c7201c874040ae7bd058a03656c02174d0251c87404090341367a03656c0a64aef7618874040d85cda159f3656c0c491ac6818874040bbe70a009f3656c0c7c672011e874040fcd3fce79f3656c02c02ad0a1e8740406d301eef9f3656c0a4f6c7201c874040
  bbox:
  - -88.8535402
  - 33.0554324
  - -88.8534546
  - 33.0556043
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000110 — Baptist Church of Christ at Sardis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

1917 small wood-frame vernacular one-room church, rectangular, high-pitched front-gable roof with gable returns, two symmetrically placed front doors, four 4/4 double-hung windows per side (78x38 in), clapboard walls. Section 7 + exterior photos in Text PDF viewed (Photos PDF not digitized separately).

## Match decision

Chosen GERS `881ae9a4-3f05-47d9-bfc4-1e260f87af09` v4. NPS point ~11 km NE; address 2185 Sardis Rd coords 33.0556,-88.8536 give 8.0x19.0 m rectangular footprint (area ~128 m2) matching front-gable church form, vs squarer 146 m2 neighbour. Fresh Overture fetch, flagged reassigned.
Anchor = footprint ring vertex-mean (-88.8535021, 33.0555277), never the NRHP point
(-88.91171698299996, 33.14657860400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 8, 17, 4.0, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (270 deg from east).
2. Openings/features: 2 front bays, 4 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['steps', 'vent'];
   bands/sign/lettering simplified as noted.

Heights eave 4.0 m / total 7.8 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.
