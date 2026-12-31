---
nrhp_ref: 06000108
name: Manhattan School
state: nevada
county: nye
city: Manhattan
address: Gold St. bet. Mineral St. and Sexter Ave.
gers_id: 72f1c210-062a-4c6f-87ef-5df255556e06
overture_version: 2
status: finished
held_reason: null
lon: -117.0748596125
lat: 38.5395346875
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000108
anchor:
  lon: -117.0748596125
  lat: 38.5395346875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e7ad15c8c7445dc068d59ddd10454340bbeead48cc445dc06787aefa12454340c1c2eee0cc445dc0fe52f5e10f4543407a5ee0a8cb445dc0405c284f0f45434033af7ec7cb445dc0c92bc6af0e454340639813b4c9445dc08828cbb50d454340990a968fc9445dc016c90d750e45434011e50b5ac8445dc08251eee30d454340e7ad15c8c7445dc068d59ddd10454340
  bbox:
  - -117.0750048
  - 38.5394809
  - -117.0746937
  - 38.5396417
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000108 — Manhattan School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1913 single-story school, 2,816 sq ft, rectangular with 8x25 ft entry foyer projecting south, hipped roof with intersecting gable over entry, bell tower on foyer, flagstaff on ridge, double-hung windows, originally pressed-metal ashlar/shingle panels, later stucco over walls (Section 7 pp.1-2; Photos PDF not digitized, photo log in Text). Outhouse contributing, not modelled.

## Match decision

Top candidate point-in-footprint, name Manhattan Museum & Library, score 105.
Anchor = footprint ring vertex-mean (-117.0748596125, 38.5395346875),
never the NRHP point [-117.07480925399994, 38.53959506800004]. Footprint 296.4 m2,
dist 0.0 m, score 105.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Manhattan Musuem & Library. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 7.6 m. Eave 4.2 m from 12 ft ceilings (Section 7); ridge/bell tower from photo-log form, inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 06000108 Manhattan School

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/4/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Hipped roof reads as a near-flat slab and the bell tower/entry gable are undersized against the documented foyer projection; flagstaff is a hairline.
footprintProblem: none

## Assessment
Point-in-footprint named match, stucco palette and window rhythm correct; text/photo-log only (Photos not digitized), so form judged against Section 7.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Raise hip pitch/ridge definition, enlarge bell tower and intersecting entry gable, thicken flagstaff; keep regular double-hung rhythm.
