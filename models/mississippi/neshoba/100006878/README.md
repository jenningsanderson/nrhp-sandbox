---
nrhp_ref: 100006878
name: Booker T. Washington High School
state: mississippi
county: neshoba
city: Philadelphia
address: 234 Carver Ave.
gers_id: cf6e72fa-379e-45ac-bb8d-52ca0fa56df2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.1180943
lat: 32.7787552
eave_height_m: 4.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006878.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006878.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006878
sculpt: sculpt.py
anchor:
  lon: -89.1180943
  lat: 32.7787552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000007db4931c8b4756c0fe98d6a6b1634040be897cf28b4756c0281884a8b1634040656f29e78b4756c0b213b93bc66340409315681c8f4756c02f91c140c6634040ec2fbb278f4756c0465f419ab1634040eca2e8818f4756c0db1e189bb16340400a01af858f4756c0c1dbcd9daa6340403338a517904756c0559ba49eaa634040d4186316904756c0a1d05735ad6340400e9b6d13934756c08a8e8939ad6340406dbaaf14934756c03826d588aa63404025eb7074954756c08b24308caa63404042493778954756c083948e28a363404070140fde8d4756c05f1ad01ca3634040cf3351df8d4756c0c575e7e4a06340407ddf09078c4756c0073763e2a063404041237dff8b4756c095641d8eae634040e89260608c4756c095641d8eae63404053d3895f8c4756c0cae77008b0634040ddd3d51d8b4756c0a068c306b06340407db4931c8b4756c0fe98d6a6b1634040
  bbox:
  - -89.1184979
  - 32.7783473
  - -89.1178657
  - 32.7794877
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006878 — Booker T. Washington High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: not-digitized at NPS; MDAH nomination substitute in nps-cache)

1948 one-story concrete-block school (L.L. Brasfield), long side-gable asphalt roof, scored red-brick veneer added 1959, central east entrance between pilasters once extending above roofline, 12-light steel awning windows in classroom groups of five on east/west, 1959 flat-roof gymnasium/auditorium+cafeteria addition at south end with taller gym volume and flat-roof hyphen entrance. NPS Text/Photos not digitized; MDAH nomination PDF substitute read, exterior photos viewed.

## Match decision

Chosen GERS `cf6e72fa-379e-45ac-bb8d-52ca0fa56df2` v4. polygon-overlap campus footprint area ~3368 m2 chosen over 102 m2 annex at NPS point: nomination main+addition is the large merged east-side complex; explicit rejection of top-scored annex, flagged merged/complex.
Anchor = footprint ring vertex-mean (-89.1180943, 32.7787552), never the NRHP point
(-89.11886111693522, 32.77908093667488).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(28, 8, 46, 14, 4.8, 'gable_u'), (-18, 2, 34, 30, 6.4, 'flat'), (2, 6, 10, 16, 4.2, 'flat')] (ou,ov,W,D,eave,roof),
   front at +v (0 deg from east).
2. Openings/features: 9 front bays, 3 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['band', 'sign'];
   bands/sign/lettering simplified as noted.

Heights eave 4.8 m / total 7.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: 1948 roof pitch lowered, large grouped steel classroom windows (groups of five) both long sides, central pilaster entrance, taller flat-roof gym with parapet/high windows and hyphen entrance, sign band removed.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
