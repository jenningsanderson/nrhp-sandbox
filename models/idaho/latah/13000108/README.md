---
nrhp_ref: '13000108'
name: Kendrick Fraternal Temple
state: idaho
county: latah
city: Kendrick
address: 614 E. Main
gers_id: bc2cd485-44ee-40ba-815b-5629e50b9959
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.65104978
lat: 46.613557279999995
eave_height_m: 8.3
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000108
  shpo_form: https://history.idaho.gov/wp-content/uploads/2018/09/Kendrick_Fraternal_Temple_13000108.pdf
sculpt: sculpt.py
anchor:
  lon: -116.65104978
  lat: 46.613557279999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000010858549a7295dc0379bd88d884e4740bc9d3358a7295dc022b6aadb8f4e4740b8205b96af295dc09f05a1bc8f4e4740b8095284af295dc0b5c2f4bd864e4740076eeef9ab295dc002bc60cb864e47409c2dc5faab295dc079beb046874e4740325294f0a9295dc0b57a3d4e874e47409d92bdefa9295dc03e78edd2864e4740c10f1835a9295dc0fdb671d5864e4740150e7338a9295dc0fcde4b86884e474010858549a7295dc0379bd88d884e4740
  bbox:
  - -116.651342
  - 46.613487
  - -116.6508354
  - 46.6137652
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000108 — Kendrick Fraternal Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1905 two-part commercial block, ~100ft long facing south on E Main, yellow brick veneer red brick accents, storefront ground level angled recessed double-door entry cast-iron pilasters/lintel, clerestory, red sign band, second level single one-over-one windows under starburst transoms segmental lintels quoining, Fraternal Temple 1905 panel, checkerboard course, corbelled parapet dentils diamond panel, east wall four bays pilasters half-circle lower windows fire escape, rear third three-story plainer red brick. Photos 1-6 (SHPO form).

## Match decision

NRHP point ~280m N of Main St row; ref candidates are south-row/merged blocks. Chosen GERS is the north-side Main St merged block from the same authoritative matches file (downtown district candidate list), depth ~30m matching documented 100ft; temple modelled as 12m-wide eastern segment by address/point longitude, position approximate. Rejected south-row candidates as wrong side of Main. Chosen bc2cd485-44ee-40ba-815b-5629e50b9959 v4, score 120.0, dist 0.0 m,
area 1100.5 m2. Anchor = footprint ring vertex-mean (-116.65104978, 46.613557279999995),
never the NRHP point (-116.65097102899995, 46.615924688000064).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 8.3 m / total 10.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.78, 0.62, 0.36, 1], roof [0.52, 0.2, 0.14, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/2/3/1 = 2.40
Verdict: HELD
Largest discrepancy: Temple is a guessed 12m eastern segment of an 1100m2 merged Main St block (NRHP point ~280m away); checkerboard course, dentilled corbelled parapet, panel and fire escape absent
footprintProblem: unsure-match
