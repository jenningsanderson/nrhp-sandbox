---
nrhp_ref: 100003952
name: McElroy-Hoye House
state: mississippi
county: newton
city: Newton
address: 400 E. Church St.
gers_id: 6cf79d1b-8210-4461-af18-8b369908cd1e
overture_version: 4
status: finished
held_reason: null
lon: -89.1589666
lat: 32.3212834
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003952
sculpt: sculpt.py
anchor:
  lon: -89.1589666
  lat: 32.3212834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003c4d66bc2d4a56c0ef7b2f1922294040be840a0e2f4a56c0b6bddd921c29404019c2d6112c4a56c0ab01ef891a29404038e1b9522a4a56c0bf9b6ed921294040796eebb82b4a56c0ee618acd222940400db8f8252c4a56c013865c04212940403c4d66bc2d4a56c0ef7b2f1922294040
  bbox:
  - -89.159122
  - 32.3211224
  - -89.1588332
  - 32.3213746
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

# 100003952 — McElroy-Hoye House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

c.1870 one-story side-gabled planter's cottage, Greek Revival/Italianate, double-pile center hall, full-width undercut front gallery on six boxed columns with balustrade, five-bay symmetrical facade, floor-length front windows, transverse-gabled rear kitchen wing giving L form, asphalt shingle roof. Section 7 + exterior photo in Text PDF viewed (Photos PDF not digitized separately).

## Match decision

Chosen GERS `6cf79d1b-8210-4461-af18-8b369908cd1e` v4. score 90.0 point-in-footprint, area 429.5 m2 incl kitchen wing.
Anchor = footprint ring vertex-mean (-89.1589666, 32.3212834), never the NRHP point
(-89.15897099999995, 32.321240000000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 6, 21, 11, 4.4, 'gable_u'), (7, -6, 9, 14, 4.0, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (270 deg from east).
2. Openings/features: 5 front bays, 3 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=gallery, chimneys=[(-9, 6, 7.8), (9, 6, 7.8)], extras=['rail'];
   bands/sign/lettering simplified as noted.

Heights eave 4.4 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: gallery made truly undercut under the main-roof slope on six boxed columns, floor-length front windows exposed, kitchen wing fenestrated, tall brick chimneys.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
