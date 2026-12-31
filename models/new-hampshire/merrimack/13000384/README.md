---
nrhp_ref: 13000384
name: Bradford Center Meetinghouse
state: new-hampshire
county: merrimack
city: Bradford
address: 18 Rowe Mountain Rd.
gers_id: 06c5fc80-9890-4358-9ae1-792d246590ab
overture_version: 4
status: finished
lon: -71.97004475
lat: 43.237478883
eave_height_m: 6.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000384
sculpt: sculpt.py
anchor:
  lon: -71.97004475
  lat: 43.237478883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000366d6bb015fe51c07a67fee2639e4540667eda4d15fe51c0974c5f19659e45402b69c53714fe51c0f0694e5e649e45408b5d914e13fe51c0a73b4f3c679e45409087bebb15fe51c0c4aae6de689e45403622180717fe51c05b34aec9649e4540366d6bb015fe51c07a67fee2639e4540
  bbox:
  - -71.9701555
  - 43.2374233
  - -71.9699284
  - 43.2375754
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b33a99b8-1099-4ff3-b880-e4c3a750e3f9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000384 — Bradford Center Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1839 two-story clapboard gable-front meetinghouse 50x44ft, granite supports, black seamed-metal gable roof, 3 bays, paired paneled doors with sidelights/frontispieces, 12/8 sash centered above, blind fanlight in pediment, three double-high 20/20 sash each side with shutters, two-stage steeple with eight turrets set back from facade. Photos PDF not digitized; text only.

## Match decision

Identity: assumptive identity_held (nomination coords). NRHP point 209m north is wrong: nomination lat/lon 43.237425,-71.970123 lies ~10m from candidate 06c5fc80 centroid; footprint 15.3x13.2m = 50x44ft nomination dims, h6.56. REJECTED nearer-size d71e2bc6 136m2. Reassigned by nomination-coordinate+size convergence, identity_held assumptive in report (score 0).
Chosen GERS `06c5fc80-9890-4358-9ae1-792d246590ab` v4, score 0.0, dist 208.7 m, area 172.6 m².
Anchor = footprint ring vertex-mean (-71.970044750, 43.237478883), never the NRHP point [-71.96966736499996, 43.23943988700006].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at 65°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): steeple rebuilt two-stage (arched stage 1, narrower belfry stage 2, crenellation, eight Gothic pinnacles, spire to 15 m); paired doors brought together with sidelights/frontispieces and one step run; side shutters added, rear reduced to single centred sash. Total height 15.0 m.

Heights eave 6.5 m / total 13.0 m from nomination form, stated
dimensions and photo proportion. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient (or text-only where noted).

## Judge reviews

# Judge review — 13000384 Bradford Center Meetinghouse
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 3/3/2/4/3 = 3.00
Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Steeple is one squat stage with four cones, not two-stage belfry with eight Gothic pinnacles/crenellation; rebuild steeple and bring paired doors together with sidelights.
footprintProblem: unsure-match
Gable-front 50x44ft block, black metal roof, centre upper sash, blind fanlight and three double-high side windows follow text (photos not digitized).
Doors are ~4.6m apart rather than paired doorways, shutters/frontispieces absent, rear windows invented as two.
Nomination-coordinate+size identity is plausible but assumptive; footprint dims exact. Silhouette detail pass fails on steeple.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Inner sidelights of the paired doors overlap between the doors; separate them and keep one sidelight pair per door.
footprintProblem: unsure-match
Two-stage steeple with narrower belfry, crenellation, eight pinnacles and spire now matches the documented silhouette, set back from the gable front.
Paired doors with frontispieces, shutters on double-high side sash, and single rear sash fix prior openings. Improvement from prior 3.00; minor regression in sidelight overlap only.
