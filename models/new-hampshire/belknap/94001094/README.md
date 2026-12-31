---
nrhp_ref: 94001094
name: Busiel, John W., House
state: new-hampshire
county: belknap
city: Laconia
address: 30 Church St.
gers_id: 2c1407a4-62dc-4418-8287-2a18d68fc9df
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (belknap-3): merged library+house footprint shared
  GERS 2c1407a4-62dc-4418-8287-2a18d68fc9df with 85002185 Gale Memorial Library; house
  modelled only in NE lobe, rematch (JUDGE)'
lon: -71.4706616
lat: 43.529870011111115
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001094
sculpt: sculpt.py
anchor:
  lon: -71.4706616
  lat: 43.529870011111115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000247b849a21de51c0105b7a34d5c34540124f763323de51c09fa5d01ed4c345407dd756a222de51c0bec4b35fd2c34540d664d70723de51c02faea70cd2c345404ee08c5022de51c084faf1f2cfc34540a13da8d521de51c019ee128bcec34540609335ea21de51c0d29d712bcec345409505b8c521de51c055c444decdc345405aed067621de51c08b7be2efcdc345402a3b585a21de51c03d0cad4ecec345406023a4c920de51c0d255babbcec345404f73976920de51c0960ff747cec345405bc52cc51fde51c0b484c65dcec34540a3186a5e1fde51c0a2ff2fe8cec345406d78d55e1fde51c019309287cfc34540fc60cf8d1fde51c05aa95615d0c34540e4f38aa71ede51c0069156c6d0c34540e47dc1131fde51c01d71c806d2c34540f1a1444b1ede51c088693a96d2c345406d7b71981ede51c01d3d7e6fd3c34540327ac95a1ede51c01766a19dd3c3454038de78d21dde51c0caa07f27d2c34540032a77fa1cde51c088974cbad2c345404cf9b59a1ade51c093c90457d4c3454075a3d9861bde51c0158843dbd6c34540f26899fb1ade51c04496163fd7c345406fb5f3a21bde51c05b2ed10fd9c345403fe99f3b1cde51c002a150aad8c34540925a28991cde51c08b6ab697d9c345407fa1478c1ede51c0c1278c1cd8c3454080d2f5e91dde51c069ce554ed6c345400ee665031fde51c0aba97697d5c34540a94e07b21ede51c064a18ca7d4c34540f0879fff1ede51c0043d2f70d4c34540eaded4511fde51c00a849d62d5c34540cb040d4721de51c0b7e79e1ad4c34540247b849a21de51c0105b7a34d5c34540
  bbox:
  - -71.4708985
  - 43.5297201
  - -71.4703738
  - 43.5300779
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (belknap-3): merged library+house footprint
    shared GERS 2c1407a4-62dc-4418-8287-2a18d68fc9df with 85002185 Gale Memorial Library;
    house modelled only in NE lobe, rematch (JUDGE)'
  sculptor_agent: c2da68ff-235b-4664-9f42-52e2b6b5d0d5
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001094 — Busiel, John W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

1865 French Second Empire frame house, 30 Church St: 2-storey+mansard 3-bay main block, 2-bay side, lower 2-storey 5-bay ell east recessed from front with 3-bay piazza, 1-storey flat former shed; rusticated wood siding, simulated corner quoins, modillion/dentil cornices and window caps, 2/2 sash with dark shutters, curved-roof mansard dormers all sides (larger centre front with sidelights), 1-bay entrance porch shallow mansard roof on paired fluted pillars, double doors sidelights/transom, tripart stained-glass window above, cupola removed 1953 (not modelled). Photo 1 viewed: white walls, dark shutters/roof, ell+piazza right, stone church beyond.

## Match decision

identity_held/merged: top score 90 point-in-footprint but footprint named Laconia Public Library 716.5m2 - merged polygon spanning library SW lobe and house NE lobe (u[-5.7,17.5] v[13.8,27.4] in frame, NRHP point inside NE lobe); REJECTED as library-only, modelled house portion only in NE lobe, library not modelled. Chosen GERS `2c1407a4-62dc-4418-8287-2a18d68fc9df` v1, score 90.0,
dist 0.0 m, area 716.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.4706616, 43.529870011111115), never the NRHP point
(-71.47056108899994, 43.530040392000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at -30°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.
5. Fix (stage-5, judge 3.00 HELD): plain hips replaced by steep curved (bell) mansards on main block, ell and porch; dormers on all slopes; dark shutters on front/side/ell windows, simulated corner quoins, modillion brackets, rusticated siding bands, tripart stained-glass window. Merged library/house polygon cannot be rematched in this dir -- house modelled in NE lobe only, library lobe not modelled, rematch owed. Regression check: 3-bay front/5-bay ell rhythm retained.

White clapboard, dark roof, dark glazing/shutters. Heights eave 7.2 m /
total 10.6 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 94001094 Busiel, John W., House
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Rematch merged library/house polygon and rebuild steep curved mansard with shutters/quoins.
footprintProblem: merged
Second Empire main block and east ell/piazza are placed in NE lobe, but mansard is a plain hip roof.
Three-bay front, side bays and ell five-bay rhythm are regular; tripart stained window simplified.
Dormers present on several slopes; dark shutters, rusticated siding, quoins and modillions absent.
Footprint is merged Laconia Public Library polygon spanning both buildings; footprint fit 2.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Rematch merged library/house polygon; house modelled only in NE lobe.
footprintProblem: merged
Steep curved mansards on main block, ell and porch, dormers on all slopes, dark shutters, simulated quoins, modillions, rusticated bands and tripart stained window restore Second Empire identity; 3-bay front/5-bay ell rhythm retained. Merged Laconia Public Library polygon keeps footprint fit at 2. Improvement from prior mean 3.00, held on footprint.
