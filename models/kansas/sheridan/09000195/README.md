---
nrhp_ref: 09000195
name: Shafer Barn
state: kansas
county: sheridan
city: Hoxie
address: Co. Rd. 50S, 1.5 mi. W. of Co. Rd. 80E
gers_id: e145101c-63ae-4877-9cfc-33d91098e841
overture_version: 4
status: held
held_reason: assumptive nearest, text-only evidence
lon: -100.28837667
lat: 39.2945415
eave_height_m: 4.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000195
sculpt: sculpt.py
anchor:
  lon: -100.28837667
  lat: 39.2945415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000004abeae5771259c0c7bb2363b5a54340a5a2b1f6771259c016c1ff56b2a5434053ca6b25741259c034daaa24b2a543406b0c3a21741259c06fd8b628b3a543401fbde13e721259c0fe648c0fb3a5434066834c32721259c044dd0720b5a5434004abeae5771259c0c7bb2363b5a54340
  bbox:
  - -100.288572
  - 39.294499
  - -100.28822
  - 39.294598
publishable: false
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
  held_reason: assumptive nearest, text-only evidence
  sculptor_agent: d25f214a-7771-4765-8e16-73aa24455f7c
  judge_agent: 8aeb3918-cebe-450b-83a8-64b4b02f9ec3
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: fc733223-fb15-443a-82ec-89ee56b0bb63
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000195 — Shafer Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized (NPS placeholder), photo log and site-plan sketch in Text PDF only. 1920 gambrel-roof barn, 2-1/2-story frame, concrete foundation, faces west east of farmhouse, red horizontal drop siding white trim, metal roof, original north concrete shed bay extending east as loafing shed open on south, sliding doors center west/east, hay door and gabled hood west, four four-light south windows, ladies' toilet 2/2 west window.

## Match decision

Assumptive nearest, identity_held: score 24.7, dist 15.3 m, area 277.5 m2, stepped bbox 30.3x10.9 m matching main barn plus north shed extending east; margin 24.7 over score-0 neighbours at 54.8 m (shed-size) and 192.6 m. Isolated farmstead; road-name evidence absent in match data.
Anchor = footprint ring vertex-mean (-100.28837667, 39.29454150), never the NRHP point
(-100.28874933999998, 39.29449628700007).

## Model / stages / palette / heights

1. Massing: main barn u[-16.6,3.3] v[-4.5,3.9] with bespoke gambrel roof, north shed strip extending east, open-south loafing posts. 2. Openings: west/east sliding doors, hay door, documented south/west windows. 3. Refinement: concrete foundation band, hay hood/track, white eave/corner trim. Palette red siding / silver metal roof / white trim. Heights eave 4.4 / total 9.2 m inferred from 2-1/2-story form; no photos digitized, proportions flagged. Mapillary not used.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): haymow side windows moved below eave (3.1-4.25 m) so they no longer pierce the gambrel slope; west hay door widened to 2.4 m with a true gabled hay hood (ridge E-W) replacing the flat slab. Regression vs stage-3: gambrel/shed/sliding doors unchanged.

## Judge reviews

# Judge review — 09000195

Scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: haymow side windows are placed above the eave piercing the gambrel slope, and the west hay door/hood read as a narrow stacked slot with a flat slab rather than a gabled hay hood
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Independent judge, stage-3 candidate.gltf render compared with nomination Section 7 and cached photos; sculpt.py not edited.

Evidence: Section 7 only; Photos PDF not digitized, site-plan sketch viewed (shafer-t-12) vs render-09000195. Gambrel main barn, north shed bay extending east as open-south loafing shed on posts, west/east sliding doors, four south windows, concrete foundation and white trim are all present. South haymow windows at 4.9-6.0 m float in the roof plane; ladies'-toilet and shed-door placement unverifiable without photos. Red siding WALL=[0.50,0.18,0.13]/silver metal roof/white trim matches text. Stepped footprint matches barn+shed form but identity is assumptive nearest (score 24.7, 15.3 m), so footprint 3. Regression/detail: south windows regular; no chimney/dormer/signage documented, hay hood silhouette is the weak detail.

## Re-judge — stage-5 (independent)
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: proportions/heights remain inferred with Photos PDF not digitized, and identity is assumptive nearest (score 24.7, 15.3 m)
footprintProblem: none

Order massing/openings/features/materials/footprint. Stage-5 render vs Section 7/site plan: gambrel barn + north shed/loafing extension, sliding doors, four south windows; haymow windows now below eave clear of gambrel slope, west hay door widened with true gabled hay hood replacing flat slab. Red siding/silver metal roof/white trim matches text. Regression vs stage-3: gambrel/shed/doors unchanged, windows regular, no chimney/dormer/signage invented.
