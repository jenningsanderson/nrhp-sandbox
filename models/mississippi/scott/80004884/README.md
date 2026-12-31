---
nrhp_ref: 80004884
name: US Post Office--Forest
state: mississippi
county: scott
city: Forest
address: 119 Second St.
gers_id: 58f4f808-f4de-4808-a16b-5bc33b33e1a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.4727699
lat: 32.3628414
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004884.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004884.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004884
sculpt: sculpt.py
anchor:
  lon: -89.4727699
  lat: 32.3628414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005c1146fd3f5e56c07d1b0703742e404025c1655f435e56c0dc099ba6742e4040e37217bc435e56c0098783296f2e40401bc3f759405e56c03f58c6866e2e40405c1146fd3f5e56c07d1b0703742e4040
  bbox:
  - -89.4728842
  - 32.362748
  - -89.4726556
  - 32.3629349
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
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

# 80004884 — US Post Office--Forest

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Colonial Revival brick post office, raised basement, one full story with wooden frieze and denticulated cornice, standing-seam metal hip roof over lobby (flat rear), square two-stage wooden cupola with circular openings, pilasters, peaked metal roof and weathervane, five-bay facade window-window-door-window-window, Tuscan-column doorway, 12/12 sash with limestone lintels/sills. Photos 1-2 viewed.

## Match decision

Chosen GERS `58f4f808-f4de-4808-a16b-5bc33b33e1a0` v2. score 90.0 point-in-footprint, area 365.4 m2, OSM+ML sources.
Anchor = footprint ring vertex-mean (-89.4727699, 32.3628414), never the NRHP point
(-89.47269444299997, 32.36276506000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 19, 17, 5.6, 'hip')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 5 front bays, 5 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['cupola', 'band', 'steps'];
   bands/sign/lettering simplified as noted.

Heights eave 5.6 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: hip roof split from flat rear work area with parapet, smaller raised two-stage cupola with circular openings, raised basement, denticulated cornice/frieze, Tuscan doorway, dark 12/12 sash.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
