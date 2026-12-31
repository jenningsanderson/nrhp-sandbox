---
nrhp_ref: 06000195
name: Porterville General Store
state: mississippi
county: kemper
city: Porterville
address: Old MS 45
gers_id: 76bb7ffb-f3d0-4222-9d2b-8f9422aeb808
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -88.4718105
lat: 32.68804
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000195
sculpt: sculpt.py
anchor:
  lon: -88.4718105
  lat: 32.68804
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000085251e50361e56c0b0e3bf40105840406b44300e2e1e56c0daaa24b20f584040e38e37f92d1e56c05073f22213584040fc6f253b361e56c026ac8db11358404085251e50361e56c0b0e3bf4010584040
  bbox:
  - -88.472065
  - 32.687979
  - -88.471556
  - 32.688101
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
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

# 06000195 — Porterville General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

1913 wood-frame general store, brick foundation, corrugated-tin gable roof, full-width west porch/porte-cochere on wood posts, central double-leaf 10-light doors flanked by paired 18-pane windows, two-story rear bank/post-office section, one-story rear storage with shed roof. Photos 1-2 viewed.

## Match decision

Chosen GERS `76bb7ffb-f3d0-4222-9d2b-8f9422aeb808` v4. score 90.0 point-in-footprint, area 551.3 m2; 47.7 m long footprint spans store+rear sections.
Anchor = footprint ring vertex-mean (-88.4718105, 32.6880400), never the NRHP point
(-88.47182932199996, 32.68807457200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 14, 13, 18, 4.6, 'gable_v'), (0, -2, 12, 14, 6.8, 'gable_v'), (0, -16, 12, 14, 3.8, 'shed')] (ou,ov,W,D,eave,roof),
   front at +v (180 deg from east).
2. Openings/features: 3 front bays, 5 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=awning, chimneys=[(-6, -2, 7.6)], extras=['sign', 'brackets'];
   bands/sign/lettering simplified as noted.

Heights eave 4.6 m / total 8.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: side tall windows replaced by five/six small high transom-breeze units with side doors and awnings, paired storefront windows, X-braced porte-cochere, gas pumps, both chimneys.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
