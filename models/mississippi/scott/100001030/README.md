---
nrhp_ref: 100001030
name: Hillsboro Methodist Church and Cemetery
state: mississippi
county: scott
city: Hillsboro
address: Old Highway 35 N.
gers_id: b522eeda-edab-450e-9e41-c8cdab9558cb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.512991
lat: 32.4545255
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001030
sculpt: sculpt.py
anchor:
  lon: -89.512991
  lat: 32.4545255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009a5e622cd36056c0598b4f01303a40409eb30584d66056c0598b4f01303a40409eb30584d66056c05b272ec72b3a40409a5e622cd36056c05b272ec72b3a40409a5e622cd36056c0598b4f01303a4040
  bbox:
  - -89.513093
  - 32.454461
  - -89.512889
  - 32.45459
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001030 — Hillsboro Methodist Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

c.1928 one-story wood-frame Craftsman church, rectangular 40x49 ft, high-pitched gable roof, 20x8 ft east front porch with front gable on two boxed columns, eleven concrete steps, 6/6 windows 36in x 6ft6 (six per side, two front), brick piers. Section 7 + photos in Text PDF viewed (Photos PDF not digitized separately).

## Match decision

Chosen GERS `b522eeda-edab-450e-9e41-c8cdab9558cb` v4. score 29.4, nearest footprint dist 10.6 m, area 274.4 m2, next candidate 114 m; assumptive nearest flagged. Footprint 19.2x14.3 m vs documented 14.9x12.2 m, model uses documented size inside footprint.
Anchor = footprint ring vertex-mean (-89.5129910, 32.4545255), never the NRHP point
(-89.51277799999997, 32.454444000000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 12.5, 15, 4.6, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (0 deg from east).
2. Openings/features: 3 front bays, 6 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=frontgable, chimneys=[], extras=['steps'];
   bands/sign/lettering simplified as noted.

Heights eave 4.6 m / total 8.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: rear T-plan four-room addition added, porch narrowed to 20x8 ft on two boxed columns with eleven steps, invented rear six-window rhythm removed, documented 40x49 ft plan inside the oversize footprint.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
