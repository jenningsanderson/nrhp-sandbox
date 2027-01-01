---
nrhp_ref: '72001292'
name: Sistersville City Hall
state: west-virginia
county: tyler
city: Sistersville
address: City Sq., Main and Diamond Sts.
gers_id: ff53db59-703a-4702-ae06-b6cfbb6a735b
overture_version: 2
status: finished
held_reason: null
lon: -80.99640530416667
lat: 39.56477840833333
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001292
anchor:
  lon: -80.99640530416667
  lat: 39.56477840833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000890ad5cdc53f54c08dbe38a748c843408392b87dc53f54c03ada82ef47c8434077d09101c53f54c02e5adb6f48c8434054b59377c43f54c02efeb62748c8434048217f1fc43f54c058d9887148c84340a8cd93c6c33f54c0ab3308bd48c843408a6fcdc2c33f54c06f8be88d49c843402baf4b43c33f54c0630b410e4ac843408425c396c33f54c003e962d34ac8434049522d7dc33f54c02d7c7dad4bc84340251d8aa7c33f54c0bbc09b244cc84340ba217cdec33f54c0b573f5be4cc843400dd81f72c43f54c09d5f39e74cc84340d18ec0c4c43f54c05b84189e4dc84340a1945a39c53f54c0bb021b214dc843400055dcb8c53f54c0203e552a4dc843406503441cc63f54c014aa40d24cc8434083bd2e68c63f54c0fd0b4e8e4cc84340a0490790c63f54c0a4f496bc4bc843407c879114c73f54c0a43c4e2c4bc8434000975bb5c63f54c00a641b5d4ac8434065d295bec63f54c0c389439149c843401d82f45ec63f54c05835adb948c843406b083312c63f54c0f3f972b048c84340890ad5cdc53f54c08dbe38a748c84340
  bbox:
  - -80.9965259
  - 39.5646953
  - -80.9962929
  - 39.5648687
publishable: true
footprint_problem: assumptive
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72001292 — Sistersville City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Sistersville City Hall: 2-story red brick+stone on circular plot, square each side centrally 3-sided bay window, symmetrical polygonal figure-in-circle, doors/windows symmetrical stone podiums, stone belt course between stories, subdued Classical cornice, low pitched slate roof, small open cupola formerly, iron fence. Photos PDF not digitized - text-only.

## Match decision

REASSIGNED: top score 90 point-in-footprint is plain 89.6 m2 rectangle; chosen 2nd candidate ff53db59 score 47.1 dist 32.9 m name-sim 1.00 'Sistersville City Hall', 247.1 m2, 24-vertex polygonal outline matching documented square-with-bays geometry uniquely. NRHP point evidently offset. Flagged reassignment; judge verify.
Anchor = footprint ring vertex-mean (-80.99640530416667, 39.56477840833333),
never the NRHP point [-80.99680260199995, 39.56490286500008]. Footprint 247.1 m2,
dist 32.9 m, score 47.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Sistersville City Hall'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.2 m. Eave 7.6/total 10.2 (cupola) from 2 stories+low slate roof; Overture height of top candidate not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Text-only model: each 3-sided bay now roofed with hipped polygonal cap tying into main low slate hip (no flat exposed bay tops); stone belt course, cornice and base carried around bays via expanded trim prisms. Symmetrical doors added each side per text with centre ground bay window suppressed behind each door, stone podiums/steps at all four doors, octagonal iron-fence rail on circular plot. Former cupola omitted as removed/former (TOTAL now 9.5 m hip top). Core/bays enlarged toward 247.1 m2 exact-name polygon. Reassignment remains flagged assumptive pending photo/map confirmation of exact-name polygon vs 32.9 m offset NRHP point.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.
