---
nrhp_ref: 85002781
name: Millville School
state: new-hampshire
county: merrimack
city: Concord
address: 2 Fiske Rd.
gers_id: 93cc8094-22f0-49d6-bcfb-ec2f48274430
overture_version: 1
status: finished
held_reason: null
lon: -71.5741257
lat: 43.1973659
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002781
sculpt: sculpt.py
anchor:
  lon: -71.5741257
  lat: 43.1973659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b2c52412bbe451c035796fb147994540de42b2dbc2e451c0726f7ec344994540ea944737c2e451c06ebeb62341994540c7dba568c0e451c05b6732d24199454044149337c0e451c056f2b1bb4099454075b80ceebde451c03ec450984199454004a1061dbee451c0f63f65a1429945408e452e93bce451c0deb5df354399454052cebcc1bce451c0d7f26f3c4499454059219b9abae451c0068b790c45994540b2c52412bbe451c035796fb147994540
  bbox:
  - -71.5743932
  - 43.197288
  - -71.5738894
  - 43.1975004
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
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002781 — Millville School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1923 brick Georgian Revival school, 1 story over semi-exposed basement, abbreviated T plan, broad hipped roof, granite beltcourses, 6/6 main and 3/3 basement windows; south front 7 bays, center 3-bay pavilion, pedimented columned porch, double doors+transom, shed dormer above, arched/fanlight recessed windows; 1954 flat-roof kindergarten wing east with secondary entrance; chimneys at ridge ends+center. Photos viewed front.

## Match decision

Chosen 93cc8094 score34.1 dist5.9m area506.7m2 stepped outline matching main+pavilion+east wing; margin over all others (score0, >216m). Confident.
Anchor = footprint ring vertex-mean (-71.5741257, 43.1973659), never the NRHP point (-71.57400114799998, 43.19731053400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.8x16.4 m frame (u at 14.4 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 5.8 m / total 8.6 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge HELD 3.40): 1954 east wing lowered (3.9m walls/4.15m flat roof, was 4.9/5.25) and shortened/inset; porch pyramid replaced with pedimented gable (trim gable) matching south-front photos; pavilion's own hip replaced with subordinate shed roof; brick deepened from pale tan. Window regularity retained.

## Judge reviews

# Judge review — 85002781 Millville School
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Lower/shrink the 1954 east wing (now nearly main-eave height) and give the porch a pedimented gable instead of a pyramid, matching the south-front photos.
footprintProblem: none
Section 7/photos: 1 story over semi-exposed basement, abbreviated T plan, broad hipped roof, center pavilion, pedimented columned porch, shed dormer, arched recessed windows, flat-roof 1954 east wing, ridge-end+center chimneys.
Model captures hip roof, pavilion, dormer, arched/basement window rhythm, beltcourses, porch columns and three chimneys; bay regularity is good.
East wing is too tall/long and pavilion gets its own hip, flattening the T-plan hierarchy; brick renders pale tan.
Footprint stepped outline matches main+pavilion+wing confidently; just below pass bar on massing/materials.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Chimneys lack documented hipped sheet-metal caps and the 1954 wing secondary entrance/ramp is absent.
footprintProblem: none
Improvement vs prior 3.40: east wing lowered/shortened to subordinate flat-roof mass, porch now pedimented gable, pavilion hip removed, brick deepened.
Bay/basement/arched-window regularity retained vs stage 3; no complexity-without-evidence regression.
T-plan hierarchy and south-front identity now read correctly in render vs photos.
