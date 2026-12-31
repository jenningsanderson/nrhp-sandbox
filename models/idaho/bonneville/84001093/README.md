---
nrhp_ref: '84001093'
name: Idaho Falls Public Library
state: idaho
county: bonneville
city: Idaho Falls
address: Elm and Eastern Sts.
gers_id: d26a18c2-ba70-4abe-b378-482aab736ec9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0380115
lat: 43.4906519
eave_height_m: 6.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001093
sculpt: sculpt.py
anchor:
  lon: -112.0380115
  lat: 43.4906519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a00000010c358f06c025cc03858eebbd8be4540fdc7f8e66d025cc05bb8077cd9be45406dbf21f96f025cc0db0539ded3be45406214048f6f025cc0e1ae038cd3be45400e863aac70025cc0ad31e884d0be454067e8442770025cc02a25ba1dd0be45406d18aa0771025cc04f9143c4cdbe4540cc37ec0871025cc0b5d2b540ccbe4540c6d6d8ca70025cc0a4f732f6cabe4540afc5b82c70025cc05d9324bec9be4540fd93ae4f6f025cc0c3e80313c9be4540449c983f70025cc0ac6aee8dc6be454007509d5871025cc0ff7cb669c7be45407e97080a72025cc030ab668cc5be4540610ecc1b71025cc01e882cd2c4be4540c6466aeb71025cc0ea1e7ea3c2be4540145d177e70025cc0a9ed7085c1be454026df11ba70025cc0083e61e4c0be4540681c8fbe6e025cc009449957bfbe4540006a0f2068025cc0715bb631d1be4540704a2f206a025cc02f9402c1d2be45400098214468025cc04a534ec5d7be4540a0b426cc6a025cc049d74cbed9be454011b287516b025cc0dfca6d56d8be4540e0e297b06c025cc067c2e567d9be454010c358f06c025cc03858eebbd8be4540
  bbox:
  - -112.0382104
  - 43.4902143
  - -112.0376053
  - 43.49102
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001093 — Idaho Falls Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge stage-3 3/3/3/4/2 = 3.00 HELD, footprintProblem: too-big; stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1916 library, 1938-40 PWA remodel, one-story red brick raised basement, tripartite facade central projecting entrance pavilion, two bays each side brick piers, large metal sash units flat relieving arches terra-cotta keystones, recessed double doors brick piers, Art Deco terra-cotta, metal cornice+brick parapet, rear addition/side entrance. Photo from northwest.

## Match decision

Score38.2 dist1.8m to Museum of Idaho footprint: former library now museum, identity by site; 2377m2/88m footprint is merged museum complex, historic library block inset at west end by NRHP point, additions not modelled overscaled. Rejected Trinity Church 10.7m and modern library 348m exact-name wrong building.
Candidate score 38.2, dist 1.8m, area 2377.0m2, evidence ['dist 1.8m'].
Anchor = footprint ring vertex-mean (-112.0380115, 43.4906519), never the NRHP point [-112.03803144199998, 43.49020460200006].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 27.7x18.5 m on footprint axes (u at 62deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 6.4 m / total 8.0 m (pavilion parapet) from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.28, 0.2, 1], roof [0.27, 0.25, 0.23, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Historic block extent within merged museum approximate; window units plain dark, no 12-panel grid invented. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Taller stepped Art Deco entrance pavilion (total 8.0m), trim piers/rope columns, keystone blocks and brick piers between bays, basement windows, outset side entrance, brick parapet + metal cornice bands. Historic west-end inset kept; cap stands.

## Judge reviews

# Independent judge — 84001093 Idaho Falls Public Library

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic library block is inset at the west end of the merged 2,377 m2 museum-complex footprint, so its extent/placement is unverified and footprint fit is capped at 2; entrance pavilion is low and Art Deco terra-cotta detail is only bands.
footprintProblem: too-big

One-story red-brick block on a raised basement with central projecting entrance pavilion, two large windows each side, side/rear windows, cornice/parapet bands and entry steps matches the northwest photo's tripartite facade.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic block inset at west end of merged 2,377 m2 museum footprint (cap 2); entrance pavilion still rises barely above the roofline unlike the photo and rear/side elevations are blank, despite stepped Art Deco trim and keystones.
footprintProblem: too-big
