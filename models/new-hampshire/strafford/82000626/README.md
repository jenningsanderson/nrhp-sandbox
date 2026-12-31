---
nrhp_ref: 82000626
name: Samuel Wyatt House
state: new-hampshire
county: strafford
city: Dover
address: 7 Church St.
gers_id: 372019c3-b95d-495b-ae83-b0fe42d3fb08
overture_version: 2
status: finished
held_reason: null
lon: -70.8749595
lat: 43.191711166666664
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000626.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000626.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000626
sculpt: sculpt.py
anchor:
  lon: -70.8749595
  lat: 43.191711166666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007e3b8908ffb751c04e61a5828a9845405340daff00b851c0d13fc1c58a9845401de5603601b851c0de550f9887984540fb761211feb751c04a0c022b87984540a81c93c5fdb751c07db1f7e28b9845400cc85eeffeb751c0bea085048c9845407e3b8908ffb751c04e61a5828a984540
  bbox:
  - -70.875074
  - 43.191625
  - -70.874864
  - 43.191773
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000626 — Samuel Wyatt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

1835 2-story Greek Revival frame, white clapboard, 6/6 sash; south gabled facade, door at extreme left with sidelights+louvered fan, ridge-roofed portico on two Doric columns, full pediment with centered sash in tympanum; 2-story north ell (kitchen/bedroom), further extension to garage; two chimneys with pointed arched caps + third west chimney. Photos viewed: east elevation long side, ell and garage at rear.

## Match decision

Top candidate 372019c3 score31 dist9.0m area196m2 (main+ell+garage extent) accepted assumptive (<=25m, corner Church/Middle convergence). Rejected dfb6d9f8 First Parish Church, 889bb6cb Greek Orthodox, 9d87a691 St Thomas (named churches), aa86de3c neighbour house.
Anchor = footprint ring vertex-mean (-70.8749595, 43.191711166666664), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination dimensions/form and
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82000626 Samuel Wyatt House
Judge agent: separate judge
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Garage extension is a roofless stub and chimney pointed-arch caps are absent; finish/remove stub and add caps.
footprintProblem: unsure-match
Greek Revival white clapboard, south gable facade, door at extreme left, portico and pediment sash match evidence.
North ell and regular side windows are present; three chimneys are placed as documented.
Cornice/foundation bands support form.
Assumptive corner match is plausible after rejecting named churches, but not name-proven.
