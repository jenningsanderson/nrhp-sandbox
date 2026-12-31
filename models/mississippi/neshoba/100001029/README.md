---
nrhp_ref: 100001029
name: Mt. Zion Methodist Church
state: mississippi
county: neshoba
city: Philadelphia
address: 11191 Cty. Rd. 741
gers_id: 46e19e0d-8a82-4cba-a366-eb69f39e7c5e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -88.9915379
lat: 32.7816519
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001029
sculpt: sculpt.py
anchor:
  lon: -88.9915379
  lat: 32.7816519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000bd434074773f56c08602b683116440409f3e027f783f56c03d2d9a290864404006ce63de743f56c056ffd6040764404035f6db8d743f56c0bfd76bd509644040ca987109763f56c0e3db604d0a644040ed88f9a8753f56c0e12b15af0d6440408f6c53e1743f56c0470b2b700d644040bec2ddb4743f56c0c382fb010f644040adfbc742743f56c05814c0de0e644040d047742a743f56c081a7dab80f644040890b40a3743f56c03f1471df0f644040cab5b28e743f56c05137ab9910644040bd434074773f56c08602b68311644040
  bbox:
  - -88.9917295
  - 32.7814642
  - -88.9914652
  - 32.7817845
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001029 — Mt. Zion Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

1966/1971 L-shaped one-story brick-veneer concrete-block church, cross-gable asphalt-shingle roof, soldier-course eave band, three-bay east sanctuary facade with tall central aluminum window in white stucco band, aluminum pyramid spire on square base at ridge, fellowship/office wing. Section 7 + exterior photos in Text PDF viewed (Photos PDF not digitized separately).

## Match decision

Chosen GERS `46e19e0d-8a82-4cba-a366-eb69f39e7c5e` v1. NPS point ~3.7 km SW; nomination coords 32.781389,-88.991389 give OSM footprint named 'Mount Zion Church' at point, area ~542 m2. Fresh Overture fetch, flagged reassigned.
Anchor = footprint ring vertex-mean (-88.9915379, 32.7816519), never the NRHP point
(-89.02793272399998, 32.759471536000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(10, -6, 20, 13, 5.2, 'gable_u'), (-8, 0, 16, 16, 3.8, 'gable_u')] (ou,ov,W,D,eave,roof),
   front at +v (0 deg from east).
2. Openings/features: 3 front bays, 5 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['spire', 'cross', 'band'];
   bands/sign/lettering simplified as noted.

Heights eave 5.2 m / total 8.8 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: tall thin pyramid spire on square base, tall central sanctuary window in white stucco band, cross in gable, dark glass, smaller wing windows.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
