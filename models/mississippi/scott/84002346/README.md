---
nrhp_ref: 84002346
name: Lake Railroad Station
state: mississippi
county: scott
city: Lake
address: Brook St.
gers_id: 5f755a1c-db57-483e-a2cf-8751a750b510
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.3284819
lat: 32.3430213
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002346
sculpt: sculpt.py
anchor:
  lon: -89.3284819
  lat: 32.3430213
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2a79432045556c05fce6c57e82b4040d309b2af065556c0beb6c887ea2b40403842507f075556c0778604e7e72b40405d80c701055556c085ded1b5e52b4040c2a79432045556c05fce6c57e82b4040
  bbox:
  - -89.3285826
  - 32.3429477
  - -89.3283812
  - 32.3430948
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002346 — Lake Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

One-story frame railroad station with story-and-a-half gable end, multi-paned gable windows, ornate milled brackets under gable and waiting-platform roof, bay window in station master's office, board-and-batten lower walls. Photo 1 viewed (north elevation).

## Match decision

Chosen GERS `5f755a1c-db57-483e-a2cf-8751a750b510` v4. score 25.7, nearest footprint dist 14.3 m, area 161.8 m2, next scored candidate is a named church 205 m away; assumptive nearest flagged.
Anchor = footprint ring vertex-mean (-89.3284819, 32.3430213), never the NRHP point
(-89.32832773899997, 32.34314887700003).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 16, 10, 4.2, 'gable_u')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=awning, chimneys=[], extras=['brackets', 'vent', 'sign'];
   bands/sign/lettering simplified as noted.

Heights eave 4.2 m / total 7.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: story-and-a-half cross-gabled end with multi-paned gable window bank, bay window, milled brackets under gable and platform roof, invented round vent deleted.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
