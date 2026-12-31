---
nrhp_ref: 09000293
name: Nordby Farmstead
state: idaho
county: latah
city: Genesee
address: 1301 Old Highway 95
gers_id: ce6b358c-2d59-4f14-96e5-a62c87dc38c2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.909322325
lat: 46.5647054
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000293
sculpt: sculpt.py
anchor:
  lon: -116.909322325
  lat: 46.5647054
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005389fc442f3a5dc04bf784364a484740a42df87e343a5dc0aa2798d64b484740af795567353a5dc09be8f351464847402935c52d303a5dc03cb8e0b1444847405389fc442f3a5dc04bf784364a484740
  bbox:
  - -116.9095095
  - 46.5645964
  - -116.9091351
  - 46.5648144
publishable: false
footprint_problem: one-of-several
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

# 09000293 — Nordby Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1904/1949 square two-story cube farmhouse, clipped pyramid/hipped roof, one-story north extension with hipped roof, east facade centered Colonial Revival projecting entry with glass-block sidelights, plate windows with metal awnings flanking, second floor single center + paired windows with green shutters, one-over-one sash, aluminum siding, center chimney. Farmstead also has red split-gable barn (4200 sq ft, separate footprint west), woodshed, tent house, pumphouse, garage. Photos 1-11.

## Match decision

Nearest candidate is a 478m2 merged house/garage blob SE of NRHP point; farmhouse modelled at cube scale inset, garage demoted SE, barn/outbuildings on other footprints not modelled. Rejected 3b1101b3 (371m2, matches 4200sqft barn) as the barn, not the house. Chosen ce6b358c-2d59-4f14-96e5-a62c87dc38c2 v4, score 0.0, dist 48.5 m,
area 477.7 m2. Anchor = footprint ring vertex-mean (-116.909322325, 46.5647054),
never the NRHP point (-116.90968392499997, 46.56522314700004).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -13 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 6.2 m / total 8.8 m from nomination form, documented
dimensions and photo proportion. Wall [0.92, 0.92, 0.9, 1], roof [0.3, 0.28, 0.27, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 478m2 merged house/garage outline: cube house inset unverified, blank detached garage block modelled, barn/outbuildings of farmstead absent; shutters black not green
footprintProblem: one-of-several
