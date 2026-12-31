---
nrhp_ref: 94000065
name: Masonic Hall, Old
state: mississippi
county: winston
city: Louisville
address: 311 W. Park St.
gers_id: 675ab77e-3019-42cc-94fd-15d5393677e3
overture_version: 4
status: finished
held_reason: null
lon: -89.0561857
lat: 33.1220592
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000065
sculpt: sculpt.py
anchor:
  lon: -89.0561857
  lat: 33.1220592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e28c23c9a4356c0e59a02999d8f4040d7bdbacf964356c0ebcd03b39d8f40406578a2da964356c024928daca18f4040bde2a9479a4356c01e5f8c92a18f40402e28c23c9a4356c0e59a02999d8f4040
  bbox:
  - -89.0562915
  - 33.121997
  - -89.0560798
  - 33.1221214
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000065 — Masonic Hall, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Two-story frame side-gabled Greek Revival Masonic hall, five-bay main facade divided by monumental pilasters, 9/9 double-hung windows, central double-leaf entry, pedimented east gable with stone tympanum, full entablature, 1965 one-story full-width porch with brick deck, Doric columns on brick pedestals and hip roof; former steeple removed. Photos 1-2 viewed.

## Match decision

Chosen GERS `675ab77e-3019-42cc-94fd-15d5393677e3` v4. score 31.0, nearest footprint dist 9.0 m, area 262.6 m2; assumptive nearest flagged.
Anchor = footprint ring vertex-mean (-89.0561857, 33.1220592), never the NRHP point
(-89.05628783499998, 33.122199272000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 19, 13, 6.8, 'gable_u')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 5 front bays, 3 side bays, 2 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=gallery, chimneys=[], extras=['band', 'steps'];
   bands/sign/lettering simplified as noted.

Heights eave 6.8 m / total 9.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: roof pitch lowered to the photo's shallow side gable, monumental pilasters and full entablature, east-gable pilasters, lightened porch hip on Doric columns with brick pedestals, tall 9/9 sash.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
