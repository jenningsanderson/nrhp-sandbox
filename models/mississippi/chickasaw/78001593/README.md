---
nrhp_ref: 78001593
name: Houston Carnegie Library
state: mississippi
county: chickasaw
city: Houston
address: Madison and Huddleston Sts.
gers_id: 595e30a3-fc6b-4e43-ac01-2080e72d0d14
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.0009872
lat: 33.8964494
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001593
sculpt: sculpt.py
anchor:
  lon: -89.0009872
  lat: 33.8964494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d9a4ec3e114056c0e59590b4c0f2404002c23d85124056c0805a56abc0f24040f1845e7f124056c02272fa7abef2404039ad252e114056c01c6d0b85bef24040868f8829114056c093bd4ae3bcf240401b0de02d104056c0cf79d7eabcf240403f709527104056c0246afd88baf24040acb992d30d4056c059219b9abaf24040cf3351df0d4056c0a4ac3a06bff2404004a337810e4056c0bcee0802bff24040812040860e4056c0033972eec0f2404051233ec10f4056c09dfd37e5c0f24040b04280c20f4056c050bc1468c1f24040cd830541114056c0c1012d5dc1f24040d9a4ec3e114056c0e59590b4c0f24040
  bbox:
  - -89.0011304
  - 33.8963176
  - -89.0008439
  - 33.8965273
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 78001593 — Houston Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

One-story nine-by-twelve-bay brick Prairie School library on cruciform plan, standing-seam metal hip roof, hip-roofed skylight, three chimneys, central projecting entrance section with bracketed door hood and flanking narrow windows, paired 1/1 windows, concrete lintels/sills, soldier-brick band. Photos 1-2 viewed.

## Match decision

Chosen GERS `595e30a3-fc6b-4e43-ac01-2080e72d0d14` v4. score 90.0 point-in-footprint, area 403.6 m2 cruciform outline.
Anchor = footprint ring vertex-mean (-89.0009872, 33.8964494), never the NRHP point
(-89.00094473199994, 33.89644845300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, -2, 23, 14, 4.6, 'hip'), (0, 7, 8, 5, 4.6, 'hip')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 7 front bays, 4 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[(-8, -2, 7.4), (8, -2, 7.4), (0, -6, 7.4)], extras=['band', 'steps', 'sign'];
   bands/sign/lettering simplified as noted.

Heights eave 4.6 m / total 7.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: paired 1/1 windows (nine front bays) with dark glass and lintel band, bracketed entrance hood with narrow flanking windows, hip-roofed skylight, brick chimneys, hip pitch lowered.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
