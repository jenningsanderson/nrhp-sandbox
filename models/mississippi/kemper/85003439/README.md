---
nrhp_ref: 85003439
name: Oliver House
state: mississippi
county: kemper
city: Moscow
address: 1 mi. SW of Moscow off MS 493
gers_id: 52bdb34c-1033-4034-8d23-57eb5a9a7f40
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -88.8147363
lat: 32.7016851
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003439.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003439.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003439
sculpt: sculpt.py
anchor:
  lon: -88.8147363
  lat: 32.7016851
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000057b263233456c08a198634cf59404065051ac7233456c08202efe4d3594040dba2714d263456c0db4df04dd35940409f8ac0fd253456c019309287cf59404076cc2f39243456c0ef3a1bf2cf5940401796e425243456c025b03907cf5940400057b263233456c08a198634cf594040
  bbox:
  - -88.8148378
  - 32.7016305
  - -88.81466
  - 32.701779
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003439 — Oliver House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

One-story clapboard dog-trot house on brick piers, broken-slope gabled roof overhanging gable ends, NW facade recessed central porch/loggia flanked by single-bay cabinet rooms, molded box columns with scroll brackets, open central dog-trot passage, original gabled rear wing; outside-end brick chimneys missing at nomination. Photo 1 viewed.

## Match decision

Chosen GERS `52bdb34c-1033-4034-8d23-57eb5a9a7f40` v4. score 18.4, nearest footprint dist 21.6 m, area 201.8 m2, only other candidate 109 m; assumptive nearest (<=25 m) flagged.
Anchor = footprint ring vertex-mean (-88.8147363, 32.7016851), never the NRHP point
(-88.81501313899997, 32.70188785200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 16, 12, 3.8, 'gable_u')] (ou,ov,W,D,eave,roof),
   front at +v (315 deg from east).
2. Openings/features: 5 front bays, 2 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=gallery, chimneys=[], extras=['rail'];
   bands/sign/lettering simplified as noted.

Heights eave 3.8 m / total 6.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: recessed central loggia/dog-trot passage opened through between single-bay cabinet rooms, broken-slope roof, gabled rear wing, molded box columns with scroll brackets, brick piers.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
