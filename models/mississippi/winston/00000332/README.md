---
nrhp_ref: 218
name: Foster--Fair House
state: mississippi
county: winston
city: Louisville
address: 507 S. Columbus Ave.
gers_id: d25f2df7-b406-4649-ac65-2cda5b4f3451
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.0525268
lat: 33.1179708
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000332
sculpt: sculpt.py
anchor:
  lon: -89.0525268
  lat: 33.1179708
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008ad7ab7e5b4356c004d7265f1a8f4040b30ea2105c4356c0f39947591a8f40409bccd3145c4356c00a7ab9991b8f4040ee9348475e4356c0168497851b8f4040761b2f385e4356c095415a08178f4040fb1cc4735b4356c09b745b22178f40408ad7ab7e5b4356c004d7265f1a8f4040
  bbox:
  - -89.0526293
  - 33.1178904
  - -89.0524568
  - 33.1180298
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000332 — Foster--Fair House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Two-story frame weatherboard Carolina I-house, west five-bay galleried facade, six box columns, 9/9 lower and 6/6 upper sash with shutters, shouldered brick gable-end chimneys, one-story rear shed range and later south addition. Photos 1-2 viewed (west facade).

## Match decision

Chosen GERS `d25f2df7-b406-4649-ac65-2cda5b4f3451` v4. score 36.0, dist 4.0 m, area 225.8 m2; nearest footprint, house-sized vs 65 m2 outbuilding next.
Anchor = footprint ring vertex-mean (-89.0525268, 33.1179708), never the NRHP point
(-89.05243976299994, 33.11802426200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(-1, 3, 15, 9, 6.4, 'gable_u'), (-1, -4.5, 13, 6, 3.4, 'shed')] (ou,ov,W,D,eave,roof),
   front at +v (180 deg from east).
2. Openings/features: 5 front bays, 3 side bays, 2 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=gallery, chimneys=[(-8.2, 3, 8.8), (6.2, 3, 8.8)], extras=['band'];
   bands/sign/lettering simplified as noted.

Heights eave 6.4 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: rear range shrunk/fenestrated, gallery raised and opened with six box columns, shutters, sidelights/transom, chimney shoulders; model pulled inside the footprint.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
