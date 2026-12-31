---
nrhp_ref: 01000629
name: Eastman, William K., House
state: new-hampshire
county: carroll
city: Conway
address: 100 Main St.
gers_id: e333b387-e8f4-4bb6-86a7-6f46ab6aa3b4
overture_version: 4
status: finished
held_reason: null
lon: -71.122475
lat: 43.97885136
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000629
sculpt: sculpt.py
anchor:
  lon: -71.122475
  lat: 43.97885136
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f1248ee1d6c751c027abd84e4afd45402cc13d2ad9c751c0636765564afd4540b55f2d2dd9c751c02222eb5f48fd45402136fd7ed6c751c052a6875748fd4540c216bb7dd6c751c0ecaccc4a49fd4540996c9791d5c751c02e6e484849fd4540518f238cd5c751c0c1d9f7f24cfd4540102d6810d5c751c0975a4af14cfd45401c4e4f0ed5c751c0eac836154efd4540dfe7aedbd6c751c067463f1a4efd4540f1248ee1d6c751c027abd84e4afd4540
  bbox:
  - -71.1226304
  - 43.9787702
  - -71.1223789
  - 43.978946
publishable: true
footprint_problem: none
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
  sculptor_agent: 12766158-ec8c-48ff-82f5-e11f3783d6e5
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000629 — Eastman, William K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, HELD fix round).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

South-facing 2.5-story side-gable I-house c1818/c1849, 5-bay main block, center recessed entry with sidelights and Queen Anne hip-roof entry porch (turned posts/brackets), 2/1 sash with louvered blinds, attic 6/6, rear 1.5-story full-width shed element, 2-story gable-front ell at NE corner with west-bay entry, east 3-sided hip-roof bay, 2 second-story + 1 gable window, east door with gabled porch, mid-20c single-cell addition east of ell rear. Granite foundation, clapboard, metal gable roofs. Photos 1/3/5 viewed: white walls, dark shutters, gray metal roof, two brick chimneys.

## Match decision

confident: e333b387-e8f4-4bb6-86a7-6f46ab6aa3b4 v4 score 37.9 dist 2.1m area 194.6m2 name=None evidence=['dist 2.1m']. Overture release 2026-12-16.0.
Anchor = primary footprint ring vertex-mean (-71.122475, 43.97885136), never the NRHP point [-71.12255249299994, 43.97875203000007].


## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or flagged inference).
3. Refinement: bands/cornices, porches/porticoes, chimneys, dormers, signs (lettering not modelled), steps/rails as documented.
5. Stage-5 fix (judge HELD 3.40, largest discrepancy: detached ell/addition, rectangular bay): ell and single-cell rear addition now overlap the main block/ell corner (no gaps), east bay rebuilt truly 3-sided (angled cheeks, flat front, one regular sash per face, hip cap to short ridge), rear shed element deepened. Window regularity/silhouette re-checked; 5-bay rhythm unchanged.

Heights eave 6.4 m / total 8.6 m. Eave 6.4m/total 8.6m from 2.5-story form + photo proportion.
Mapillary: not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 01000629 Eastman, William K., House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Connect ell and rear addition to main block (visible gaps) and make east bay truly 3-sided
footprintProblem: none
5-bay south front, center entry/sidelights, hip porch and two chimneys match photos; white clapboard/gray metal palette correct.
Render shows ell and single-cell addition detached by gaps, weakening the connected I-house/ell massing.
East bay is a rectangular box, not the documented 3-sided hip-roof bay; rear shed element is compressed.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Rear shed/ell proportions still compressed vs main I-house
footprintProblem: none
Stage-5 fix verified in render: ell and single-cell addition now connect with no gaps and east bay is truly 3-sided with regular sash per face.
5-bay rhythm, hip porch, chimneys and white/gray palette unchanged; no regression vs stage 3. Improvement +0.40 over prior 3.40.
