---
nrhp_ref: 85002185
name: Gale Memorial Library
state: new-hampshire
county: belknap
city: Laconia
address: 695 Main St.
gers_id: 2c1407a4-62dc-4418-8287-2a18d68fc9df
overture_version: 1
status: finished
held_reason: null
lon: -71.4706616
lat: 43.529870011
eave_height_m: 9.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002185
sculpt: sculpt.py
anchor:
  lon: -71.4706616
  lat: 43.529870011
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000247b849a21de51c0105b7a34d5c34540124f763323de51c09fa5d01ed4c345407dd756a222de51c0bec4b35fd2c34540d664d70723de51c02faea70cd2c345404ee08c5022de51c084faf1f2cfc34540a13da8d521de51c019ee128bcec34540609335ea21de51c0d29d712bcec345409505b8c521de51c055c444decdc345405aed067621de51c08b7be2efcdc345402a3b585a21de51c03d0cad4ecec345406023a4c920de51c0d255babbcec345404f73976920de51c0960ff747cec345405bc52cc51fde51c0b484c65dcec34540a3186a5e1fde51c0a2ff2fe8cec345406d78d55e1fde51c019309287cfc34540fc60cf8d1fde51c05aa95615d0c34540e4f38aa71ede51c0069156c6d0c34540e47dc1131fde51c01d71c806d2c34540f1a1444b1ede51c088693a96d2c345406d7b71981ede51c01d3d7e6fd3c34540327ac95a1ede51c01766a19dd3c3454038de78d21dde51c0caa07f27d2c34540032a77fa1cde51c088974cbad2c345404cf9b59a1ade51c093c90457d4c3454075a3d9861bde51c0158843dbd6c34540f26899fb1ade51c04496163fd7c345406fb5f3a21bde51c05b2ed10fd9c345403fe99f3b1cde51c002a150aad8c34540925a28991cde51c08b6ab697d9c345407fa1478c1ede51c0c1278c1cd8c3454080d2f5e91dde51c069ce554ed6c345400ee665031fde51c0aba97697d5c34540a94e07b21ede51c064a18ca7d4c34540f0879fff1ede51c0043d2f70d4c34540eaded4511fde51c00a849d62d5c34540cb040d4721de51c0b7e79e1ad4c34540247b849a21de51c0105b7a34d5c34540
  bbox:
  - -71.4708985
  - 43.5297201
  - -71.4703738
  - 43.5300779
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002185 — Gale Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: awaiting independent judge; complex merged outline incl modern wing. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

Romanesque Revival red granite library (1901-3) + 1956-7 brick modern wing: 2-story hip-roof main block parallel Main St ending in semicircular apse with half-conical roof at SE, projecting NW pavilion with bow window + crenelated parapet, recessed central section with round stained-glass window, 1-story gabled entry porch-vestibule with semicircular arch, 3-story square tower with round corner turret, pyramidal + conical red slate roofs with copper finials, rear 2-story stack wing, 1-story office, flat-roof modern wing behind. Light granite quoins/stringcourses, deeply recessed windows, triple windows with stained-glass transoms. Photo 1 (SW front) viewed.

## Match decision

CONFIDENT: score105.1, point-in-footprint, name 'Laconia Public Library' (Gale Memorial), 716.5m2 complex outline incl. modern wing.
Chosen GERS `2c1407a4-62dc-4418-8287-2a18d68fc9df` v1, score 105.1, dist 0.0 m, area 716.5 m².
Anchor = footprint ring vertex-mean (-71.470661600, 43.529870011), never the NRHP point (-71.47080101699999, 43.52985512500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 145°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.
5. Fix (stage-5, judge 3.40 HELD): red slate/granite toned, NW pavilion hip replaced by crenelated parapet with bow-window drum glazed on three faces, central section recessed with round stained-glass window + triple arches, front windows rebuilt as regular triple groups with stained transom bands, granite quoins/stringcourses in trim. Complex merged outline incl. modern wing remains. Regression check: tower/turret/apse silhouette retained.

Heights eave 9.0 m / total 17.5 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85002185 Gale Memorial Library
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Tone red slate roofs, model bow window/crenelated NW pavilion and recessed stained-glass section accurately.
footprintProblem: complex
Main hip block, SE apse, tower/turret, entry porch, stack wing and modern wing are all present but crowded into complex outline.
Triple/stained windows simplified to generic arches; bow window is one huge arch.
Tower, conical turret and finial capture silhouette; granite quoins/stringcourses are only bands.
Confident named library footprint including modern wing; complexity and materials hold it.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Triple-window groups on main front are partly hidden behind tower/pavilion/porch masses; complex outline remains crowded.
footprintProblem: complex
Crenelated NW pavilion with glazed bow drum, recessed round stained-glass section, regular triple windows with transom bands, quoins/stringcourses and toned red slate/granite improve identity; tower/turret/apse silhouette retained without regularity regression. Modern/stack wings remain blank and crowded. Improvement from prior mean 3.40.
