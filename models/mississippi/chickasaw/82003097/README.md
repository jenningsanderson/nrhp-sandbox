---
nrhp_ref: 82003097
name: Judge Bates House
state: mississippi
county: chickasaw
city: Houston
address: S. Monroe St.
gers_id: ebe3723b-793f-4993-92d8-a91921b7c085
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -88.9978526
lat: 33.8941421
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003097
sculpt: sculpt.py
anchor:
  lon: -88.9978526
  lat: 33.8941421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000082250d24de3f56c000b26bd674f240401dead21ade3f56c03cbce7c072f24040a7745545dd3f56c036b7f8ca72f240408f1b7e37dd3f56c0684705a96ff2404096e1896adb3f56c085bcd4be6ff240409cfd8172db3f56c0558e249c71f24040dd5f3deedb3f56c04351459671f240408978ebfcdb3f56c0772a85e574f2404065e487a5dc3f56c03b6ef8dd74f2404083424ea9dc3f56c0a6c28eb575f24040fab7cb7edd3f56c0acc77dab75f24040a6b9707bdd3f56c03b6ef8dd74f2404082250d24de3f56c000b26bd674f24040
  bbox:
  - -88.9979334
  - 33.8940326
  - -88.9977671
  - 33.8942172
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003097 — Judge Bates House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

1845-50 two-story frame/clapboard Greek Revival house, gable roof, exterior brick chimneys, three-bay facade, giant-order portico with coupled vernacular Doric columns, pair of bay windows, small cantilevered balcony, pilasters and dentiled cornice, single-pile plan with large rear ell. Photos 1-2 viewed (front and side/rear).

## Match decision

Chosen GERS `ebe3723b-793f-4993-92d8-a91921b7c085` v4. NPS point on merged library block north (655 m2, rejected as merged/wrong); 330 S Monroe coords 33.894111,-88.997858 give footprint at point area ~197 m2, 15.4x20.4 m incl rear ell. Flagged reassigned.
Anchor = footprint ring vertex-mean (-88.9978526, 33.8941421), never the NRHP point
(-89.00029197399994, 33.896278719000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 3, 13, 9, 6.8, 'gable_u'), (2, -6, 8, 10, 5.2, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 3 front bays, 3 side bays, 2 floor(s),
   arch openings per Section 7/photos.
3. Refinement: porch=portico, chimneys=[(-6.8, 3, 9.6), (6.8, 3, 9.6)], extras=['balcony', 'band'];
   bands/sign/lettering simplified as noted.

Heights eave 6.8 m / total 9.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: pedimented giant-order portico on coupled Doric columns, pair of hip-capped bay windows, facade pilasters and dentiled cornice, detached fan ornaments deleted.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
