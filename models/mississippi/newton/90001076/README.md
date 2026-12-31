---
nrhp_ref: 90001076
name: Alabama and Vicksburg Railroad Depot
state: mississippi
county: newton
city: Newton
address: S. Main St.
gers_id: be4dd8f0-d335-4ebd-8981-9385b68c686a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.1623374
lat: 32.3203364
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001076
sculpt: sculpt.py
anchor:
  lon: -89.1623374
  lat: 32.3203364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005fc2572a5e4a56c000e65ab40029404083a44fab684a56c0b0ac342905294040e292e34e694a56c0e8d19edc00294040beb0ebcd5e4a56c0370bc567fc2840405fc2572a5e4a56c000e65ab400294040
  bbox:
  - -89.1626775
  - 32.3202028
  - -89.1619974
  - 32.32047
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001076 — Alabama and Vicksburg Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

1904 one-story two-by-eleven-bay brick depot approx 170x28 ft, brick pilasters dividing bays, granite belt course, gable-on-hip west end and gabled east end, widely overhanging eaves on brackets, exposed purlins and round gable ventilators, corbelled brick cornice, symmetrical west facade, box bay, baggage/freight doors. Photo 1 viewed (west front).

## Match decision

Chosen GERS `be4dd8f0-d335-4ebd-8981-9385b68c686a` v2. score 90.0 point-in-footprint, area 933.7 m2; footprint 64x29.5 m includes platform/canopy, model uses documented 51.8 m length inside it.
Anchor = footprint ring vertex-mean (-89.1623374, 32.3203364), never the NRHP point
(-89.16243259999999, 32.320309277000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 12, 54, 4.4, 'gable_v')] (ou,ov,W,D,eave,roof),
   front at +v (180 deg from east).
2. Openings/features: 2 front bays, 11 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=awning, chimneys=[], extras=['band', 'vent', 'sign'];
   bands/sign/lettering simplified as noted.

Heights eave 4.4 m / total 7.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: shortened to documented 170 ft, gable-on-hip west and gabled east ends, brick pilasters between eleven bays, granite belt course, bracketed wide eaves, box bay, freight doors at scale, round ventilators, dark glass.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
