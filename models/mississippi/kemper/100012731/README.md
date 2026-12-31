---
nrhp_ref: 100012731
name: Kemper County Hospital, (Old)
state: mississippi
county: kemper
city: DeKalb
address: 14632 Highway 39 North
gers_id: f6a0fbb6-f20d-4e27-9f5f-80701621bd78
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -88.6533355
lat: 32.777152
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012731
sculpt: sculpt.py
anchor:
  lon: -88.6533355
  lat: 32.777152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000e785e05dd32956c0a8a0ec77726340404869dbd5d02956c04e9da27e7263404030270ddad02956c0bd74eed17663404060ae450bd02956c07cb372d476634040964eda0ad02956c0f3cf679b76634040e5cc1bcccb2956c0174a26a776634040032be2cfcb2956c0094845ad7a634040bf886cd6cf2956c07a8d5da27a63404048275cd9cf2956c055ab0a687d634040ae3720f8ce2956c013ea8e6a7d634040197849f7ce2956c097fcf4447c63404075e95f92ca2956c04f368a517c634040fe874f95ca2956c083b3a5587f6340408ad1cec4cf2956c0a1fa624a7f6340407eb0e7c6cf2956c0ff10d19e816340405f1b3bf2d12956c0edd3f19881634040b81e85ebd12956c0c181dab97a634040a56208a5d42956c086c54db27a6340405264ada1d42956c0a5bc564277634040b25b15f2d22956c08d7a88467763404094fd4eeed22956c01884a8b17363404046a5225fd32956c0ee04fbaf73634040e785e05dd32956c0a8a0ec7772634040
  bbox:
  - -88.6536038
  - 32.7769308
  - -88.652989
  - 32.7773932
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

# 100012731 — Kemper County Hospital, (Old)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: not-digitized at NPS; MDAH nomination substitute in nps-cache)

1949 International Style one-story X-shaped flat-roof stucco hospital, thirteen-bay south facade, concrete entry awning on stucco columns, c.1957 stucco wing, c.1950 two-story clay-tile brick nurse's home east with flat roof and covered walkway. NPS Text/Photos not digitized; MDAH nomination PDF substitute read (Section 7), figures/photo log noted.

## Match decision

Chosen GERS `f6a0fbb6-f20d-4e27-9f5f-80701621bd78` v4. score 64.2, dist 5.8 m, polygon-overlap, area 1419 m2 complex footprint.
Anchor = footprint ring vertex-mean (-88.6533355, 32.7771520), never the NRHP point
(-88.65330939989313, 32.777003633255944).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 14, 42, 13, 4.4, 'flat'), (0, -6, 16, 28, 4.4, 'flat'), (24, -2, 14, 18, 7.0, 'flat')] (ou,ov,W,D,eave,roof),
   front at +v (270 deg from east).
2. Openings/features: 13 front bays, 6 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=awning, chimneys=[], extras=['band'];
   bands/sign/lettering simplified as noted.

Heights eave 4.4 m / total 7.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: X-shaped plan built as front bar plus diagonal wings with parapets, concrete entry awning on stucco columns, brick two-story nurse's home with two window rows and covered walkway; thirteen-bay south rhythm kept.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
