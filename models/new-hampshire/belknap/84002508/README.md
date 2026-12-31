---
nrhp_ref: 84002508
name: Bay Meeting House and Vestry
state: new-hampshire
county: belknap
city: Sanbornton
address: Upper Bay and Steele Rds.
gers_id: 425da11a-4024-43e2-bc54-06d2d3d8c8c5
overture_version: 2
status: finished
held_reason: null
lon: -71.536598575
lat: 43.537761575000005
eave_height_m: 6.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002508
sculpt: sculpt.py
anchor:
  lon: -71.536598575
  lat: 43.537761575000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000db47b8da54e251c064737a83d4c44540223999b855e251c06880666bd8c445404fc296685ae251c009980a3bd6c445403d714a8a59e251c071cb4752d2c44540db47b8da54e251c064737a83d4c44540
  bbox:
  - -71.5367681
  - 43.5376685
  - -71.5364291
  - 43.5378546
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002508 — Bay Meeting House and Vestry

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Wooden Bay Meetinghouse, rectangular gable church main gable east to Upper Bay Rd, 2-stage belfry astride east ridge; granite foundation clapboard corner/sillboards, pedimented box cornice east, close verges west; east 3 bays 2 stories identical entries north/south bays, central + upper 12/8 shuttered windows, blind semielliptical pediment arch; north/south 4 tall double 1/1 windows Gothic blind louvers above; west 2 tall double 19/19 colored-glass windows, 2 attic 12/8, exterior brick chimney; belfry base blank, open upper stage railing corner pyramids semielliptical arches, parapet pyramids. Vestry separate west building in Photo 1 not in matched footprint, not modelled. Photo 1 east viewed.

## Match decision

CONFIDENT exact-name candidate 425da11a score50 name-sim1.00 area335m2 class church (dist51.3m NRHP point offset); vestry is second contributing building outside footprint, flagged.
Anchor = footprint ring vertex-mean (-71.536598575, 43.537761575000005), never the NRHP point
(-71.53612045399996, 43.53823730300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 108°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.

Heights eave 6.0 m / total 15.5 m. Eave 6.0/total 15.5m belfry parapet pyramids from Photo 1 proportion.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 84002508 Bay Meeting House and Vestry
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Model vestry as separate contributing building and split side openings into double windows with Gothic blind louvers.
footprintProblem: complex
Rectangular gable church with two-stage belfry astride east ridge matches photo and exact-name footprint.
East two entries/central windows and west tall pair are right; side four openings merge documented double windows.
Open belfry stage, railing, parapet pyramids and exterior chimney capture silhouette well.
Vestry outside matched footprint is omitted, flagged complex; church footprint itself fits.
