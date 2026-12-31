---
nrhp_ref: 07000949
name: Carroll County Court House
state: new-hampshire
county: carroll
city: Ossipee
address: 20 Courthouse Square
gers_id: b5bd6b4a-d0ee-4df8-88ba-0f0e4b1bca0a
overture_version: 1
status: finished
held_reason: null
lon: -71.1172739882353
lat: 43.685055647058824
eave_height_m: 9.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000949
sculpt: sculpt.py
anchor:
  lon: -71.1172739882353
  lat: 43.685055647058824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000002de8bd3184c751c04e147c2eaed74540e607aef284c751c066d24b31acd74540a652a2db81c751c0850bd4bda9d7454071ccb22781c751c02b5e7699abd74540be0a3a6b81c751c0614326cfabd74540e2b8420e80c751c053b70e69afd74540129c9f877fc751c07dac85feaed74540b368f0ad7ec751c0288e4d3cb1d74540d01f3fc07fc751c0bd619115b2d74540a15687927fc751c0e065868db2d74540cad2985a80c751c05796e82cb3d74540173f32c280c751c0bc2d477eb3d74540b84d02e580c751c0c8db0022b3d745400589edee81c751c0b6b28ef4b3d74540d518becf82c751c0ab9a7ba3b1d745403acac16c82c751c00542a154b1d74540e68013c083c751c01801bad4add745402de8bd3184c751c04e147c2eaed74540
  bbox:
  - -71.1174895
  - 43.6848676
  - -71.1171069
  - 43.6851793
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000949 — Carroll County Court House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1916 Colonial Revival courthouse, I-plan three brick sections same height, intersecting slate hip roofs: front (NE, +u) 2.5-story 3-bay offices, narrower central 1.5-story courtroom with tall semicircular-arch windows 3 per side, rear 2.5-story judge/jury section. Monumental 2-story gable portico center front: 4 coupled Roman Doric columns + pilasters, pediment with circular 6-pane window, name frieze (lettering not modelled), semi-elliptical arched entrance with sidelights, triple window above, limestone quoins/water table/flat arches, dentil/modillion cornice, two wide brick chimneys straddling front ridge symmetric about portico. Photos 1/3/5 viewed.

## Match decision

confident: b5bd6b4a-d0ee-4df8-88ba-0f0e4b1bca0a v1 score 39.2 dist 0.8m area 483.0m2 name=None evidence=['dist 0.8m']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.1172739882353, 43.685055647058824), never the NRHP point [-71.11737097299994, 43.68506672700005].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 61°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.

Heights eave 9.0 m / total 11.6 m. Eave 9.0m/total 11.6m from 2.5-story sections + photo proportion; portico pediment 11.0m.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 07000949 Carroll County Court House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Deepen monumental portico and add limestone quoins/pilasters
footprintProblem: none
I-plan three brick sections, intersecting hips, tall courtroom arches 3/side and twin ridge chimneys match Section 7.
Portico is only ~1.5m deep, so coupled Doric columns/pediment read as a shallow screen vs photo.
Circular pediment window, triple window, arched entrance and limestone bands present; quoins absent.
