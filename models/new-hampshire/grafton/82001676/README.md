---
nrhp_ref: 82001676
name: Lovett's by Lafayette Brook
state: new-hampshire
county: grafton
city: Franconia
address: S of Franconia on Profile Rd.
gers_id: b502958f-1083-460c-adf9-d82a7cff9bde
overture_version: 2
status: finished
held_reason: null
lon: -71.7231501625
lat: 44.204689975
eave_height_m: 3.3
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001676
sculpt: sculpt.py
anchor:
  lon: -71.7231501625
  lat: 44.204689975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000023f7747547ee51c00f290648341a464034d2f7bf48ee51c0a20a7f86371a464092fcd2ec4bee51c0989647ed341a464075bb4d6e4aee51c07c759f2d311a4640c9ab730c48ee51c069bcbe20331a46401dc70f9546ee51c059d306712f1a46404219f4ef44ee51c04c67ccc9301a46402f04ef9a46ee51c0e58fb3fa341a464023f7747547ee51c00f290648341a4640
  bbox:
  - -71.7233841
  - 44.2045728
  - -71.7229576
  - 44.2048195
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 495f6d67-e817-46f5-a782-c7e4816f3e9f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001676 — Lovett's by Lafayette Brook

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, text+photos)

Two connected Greek Revival cape structures attached at gable ends, north set back 12ft; south 38x29ft five-bay east facade central door sidelights/transom 8/8 sash, shed dormers both pitches (1927), enclosed one-story south porch, small entry porch; north 45x30ft central chimney, two entrances and five 8/8 windows, shed dormers, rear dining/kitchen/sunporch additions. Photo 1 viewed.

## Match decision

Chosen b502958f v2 score38.6 dist1.4m area404.2 name Lovetts Inn. Rejected small ML cottage/barn fragments 24-35m.
Identity: confident: name Lovetts Inn, score38.6 dist1.4m.
Anchor = footprint ring vertex-mean (-71.7231501625, 44.204689975), never the NRHP point [-71.72310063199996, 44.20460165700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 158.0°).
2. Openings/features: bay rhythm, doors, windows, dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, crosses/clocks as documented; lettering not modelled.
5. Stage-5 fix (HELD judge round): gable dormers replaced with documented wide shed dormers (low front, paired sash, single slope merging into pitch) on both pitches of the south cape and both slopes of the north cape; rear additions split into a dining block and a lower glazed kitchen/sunporch with regular rear/side windows instead of one crude shed block. Five-bay facades/shutters unchanged.

Heights eave 3.3 m / total 6.0 m from nomination form and photo proportion.
Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 82001676 Lovett's by Lafayette Brook
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Shed dormers are modelled as repeated gable dormers and rear dining/kitchen/sunporch additions are crude.
footprintProblem: complex
Two connected Greek Revival capes offset at gable ends with central chimneys match the broad form.
Five-bay facades, central doors and shuttered 8/8 sash are regular.
Enclosed south porch/entry porch are present but simplified; dormer silhouette is wrong in detail.
Named Lovetts Inn footprint is confident; rear additions make fit complex.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Rear dining/kitchen/sunporch additions remain boxy and shed-dormer count is inferred, though form is now correct.
footprintProblem: complex
Stage-5 replaces wrong gable dormers with wide low shed dormers on both pitches/slopes and splits rear additions into dining + lower glazed sunporch with regular windows.
No regression vs stage 3; five-bay facades/shutters unchanged. Improvement over prior 3.4 clears the bar despite complex rear fit.
