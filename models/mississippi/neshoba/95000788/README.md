---
nrhp_ref: 95000788
name: US Post Office (Philadelphia), Old
state: mississippi
county: neshoba
city: Philadelphia
address: 523 Main St.
gers_id: ed699107-ba23-44b2-bde5-815777d15b06
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.1089075
lat: 32.7707463
eave_height_m: 5.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000788
sculpt: sculpt.py
anchor:
  lon: -89.1089075
  lat: 32.7707463
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003f027ff8f94656c0d81d9c99aa62404033ca8ee8f94656c0a03138efa46240408ec23fb6f64656c011a56208a5624040cf9ac4c5f64656c04991c6b2aa6240403f027ff8f94656c0d81d9c99aa624040
  bbox:
  - -89.109007
  - 32.7706584
  - -89.1088081
  - 32.7708343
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

# 95000788 — US Post Office (Philadelphia), Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Stucco post office, roughly rectangular, flat roof hidden by parapet, mostly one story with west mezzanine, brick basement/water table, five-bay north facade window-window-door-window-window, middle three bays articulated by brick header arches, central entrance with semicircular fanlight, lanterns, 12/12 wooden sash, brick/limestone sills, rear loading deck. Photos 1-2 viewed.

## Match decision

Chosen GERS `ed699107-ba23-44b2-bde5-815777d15b06` v2. score 90.0 point-in-footprint, area 350.7 m2, OSM+ML sources.
Anchor = footprint ring vertex-mean (-89.1089075, 32.7707463), never the NRHP point
(-89.10884654799997, 32.77078942800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(0, 0, 18, 18, 5.4, 'flat')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 5 front bays, 5 side bays, 1 floor(s),
   rect openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['arches', 'band', 'steps'];
   bands/sign/lettering simplified as noted.

Heights eave 5.4 m / total 6.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: west mezzanine volume stepped up, parapets and brick water table added, three brick arches with fanlight and lanterns, documented sash sizes, rear loading deck; invented uniform rhythm removed.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
