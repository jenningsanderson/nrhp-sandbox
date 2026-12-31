---
nrhp_ref: 99000838
name: Boler's Inn
state: mississippi
county: newton
city: Union
address: Jackson Rd.
gers_id: 2b7efa43-2b81-43db-8459-82a0ee93d000
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.121455
lat: 32.5730104
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000838
sculpt: sculpt.py
anchor:
  lon: -89.121455
  lat: 32.5730104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000066378eb3c44756c0d6cadf185d4940405f57dd34c74756c0f4119d0a5d4940405f40d422c74756c0bd7960b653494040662085a1c44756c00b73ccc35349404066378eb3c44756c0d6cadf185d494040
  bbox:
  - -89.1215336
  - 32.5728672
  - -89.1213764
  - 32.5731536
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000838 — Boler's Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Seven-bay two-story wood-frame I-house/dog-trot inn facing south, wood siding, asphalt shingle roof, two-story undercut front porch with chamfered columns at both floors, 6/6 first-floor and 9/6 second-floor sash, central openings, rear cabinet-room section. Photos 1-2 viewed.

## Match decision

Chosen GERS `2b7efa43-2b81-43db-8459-82a0ee93d000` v4. score 33.0, dist 7.0 m, area 453.5 m2; footprint 14.7x31.7 m is merged northward with rear structures, main house modelled at south end, flagged merged/oversize.
Anchor = footprint ring vertex-mean (-89.1214550, 32.5730104), never the NRHP point
(-89.12139780399997, 32.57280538300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 10, 14.5, 9, 6.6, 'gable_u'), (0, 2, 13, 7, 3.6, 'shed')] (ou,ov,W,D,eave,roof),
   front at +v (270 deg from east).
2. Openings/features: 7 front bays, 2 side bays, 2 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=gallery2, chimneys=[(-7.4, 10, 9.2), (7.4, 10, 9.2)], extras=['rail'];
   bands/sign/lettering simplified as noted.

Heights eave 6.6 m / total 9.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: two-story undercut porch opened at both levels under the main roof with columns and rails at both levels, upper seven bays exposed, rear cabinet section fenestrated.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
