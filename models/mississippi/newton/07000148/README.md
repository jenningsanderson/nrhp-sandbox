---
nrhp_ref: 07000148
name: Newton County American Legion Post No. 89 Hut
state: mississippi
county: newton
city: Decatur
address: MS 15 N, 0.4 mi. N of jct. Country Club Rd.
gers_id: 290fe221-79b0-4ece-b180-d832d50a065a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.1101665
lat: 32.4199666
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000148
sculpt: sculpt.py
anchor:
  lon: -89.1101665
  lat: 32.4199666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ddd3d51d0b4756c09fdb95a7bd354040484211410b4756c064fa6f6fc8354040abfb11d00e4756c0b7cab84ec8354040c92bc6af0e4756c05d00755ebe354040b8c60cf90c4756c06938656ebe354040f98788f60c4756c0fee3ce96bd354040ddd3d51d0b4756c09fdb95a7bd354040
  bbox:
  - -89.1102791
  - 32.4198483
  - -89.1100535
  - 32.4201793
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000148 — Newton County American Legion Post No. 89 Hut

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

1934 one-story horizontal-log Rustic hut on brick piers, north-south axis, west main facade, dual-pitched hip roof with broad eaves over three-quarter wrap gallery on double log pillars with Y-braces, two front gablets, brick end chimneys, 8/1 front and 6/6 side sash, French doors flanking center door. Photos 1-2 viewed.

## Match decision

Chosen GERS `290fe221-79b0-4ece-b180-d832d50a065a` v4. NPS point ~1 km east of building; corrected coords 32.4200,-89.1102 (14051 MS-15) give footprint at point, area ~715 m2 incl gallery roof, 36.6x21.2 m. Fresh Overture 2026-12-16.0 fetch, flagged reassigned.
Anchor = footprint ring vertex-mean (-89.1101665, 32.4199666), never the NRHP point
(-89.09977483679317, 32.41691405632487).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(5, 0, 30, 13, 3.6, 'hip')] (ou,ov,W,D,eave,roof),
   front at +v (180 deg from east).
2. Openings/features: 7 front bays, 3 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=wrap, chimneys=[(-9, 0, 6.6), (19, 0, 6.6)], extras=['gablets'];
   bands/sign/lettering simplified as noted.

Heights eave 3.6 m / total 6.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: three-quarter gallery widened toward the footprint with double log pillars, Y-braces and brick piers, darker log walls, dark glass, French doors, hip lowered, brick end chimneys.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
