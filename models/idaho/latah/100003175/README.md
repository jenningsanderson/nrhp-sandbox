---
nrhp_ref: '100003175'
name: Campbell, Harry and Fern, House
state: idaho
county: latah
city: Troy
address: 101 E 4th St.
gers_id: 0d9637ef-6eff-4c05-8b1e-b040adde7647
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.768359675
lat: 46.736116625
eave_height_m: 3.9
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003175
sculpt: sculpt.py
anchor:
  lon: -116.768359675
  lat: 46.736116625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f6d786e52a315dc0bf93bb74385e4740cbc5ceca2c315dc0352e77c13b5e47407d5061b62e315dc0c5364eaf395e474072c284d12c315dc0bbdcbb61365e4740f6d786e52a315dc0bf93bb74385e4740
  bbox:
  - -116.7684761
  - 46.7360346
  - -116.7682432
  - 46.7361986
publishable: false
footprint_problem: too-small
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003175 — Campbell, Harry and Fern, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1927 one-and-one-half-story Tudor Revival stucco, steep cross-gabled roof, faux half-timbering in gable, decorative bargeboard/knee brackets/exposed rafter tails, prominent brick chimney, three-over-one sash, primary SW elevation to Main St, small front porch/entry, sunroom, integrated single-car garage extending SW to sidewalk with concrete facade, stone/concrete terraces (not modelled). Bulk 34x46ft plus 22ft garage wing. Photos 1-8.

## Match decision

Point-in-footprint score90, 161m2 diamond rotated to Main St grid; house modelled dominant, garage wing demoted SW within footprint (garage extension beyond outline not chased). Chosen 0d9637ef-6eff-4c05-8b1e-b040adde7647 v2, score 90.0, dist 0.0 m,
area 161.3 m2. Anchor = footprint ring vertex-mean (-116.768359675, 46.736116625),
never the NRHP point (-116.76836799999995, 46.73612000000003).
footprintProblem: too-small

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -52 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 3.9 m / total 8.3 m from nomination form, documented
dimensions and photo proportion. Wall [0.9, 0.86, 0.78, 1], roof [0.32, 0.24, 0.2, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 161m2 outline truncates 34x46ft bulk plus 22ft garage wing (garage demoted inside footprint, reads as glass sunroom); half-timbering crude
footprintProblem: too-small
