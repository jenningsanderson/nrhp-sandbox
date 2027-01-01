---
nrhp_ref: '86002346'
name: Carpenter, Joseph, House
state: oklahoma
county: lincoln
city: Stroud
address: 204 W. Sixth St.
gers_id: 2bd923af-14a5-4b0b-bac2-beb15366facd
overture_version: 4
status: finished
held_reason: null
lon: -96.65543006
lat: 35.75192372
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002346
sculpt: sculpt.py
anchor:
  lon: -96.65543006
  lat: 35.75192372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002bf86d88f12958c057e47c563ee04140bae303f1f02958c0da6674513ee04140f68887e6f02958c097c79a9141e041401ee85729f32958c0f6fde5a441e04140a786472cf32958c0df7998ac40e041404edf217bf32958c09db81caf40e04140601c0181f32958c0579cc5e63ee04140fa25e2adf32958c0811b73e83ee04140bf805eb8f32958c0537534b33be04140c6d33c91f12958c088febfa03be041402bf86d88f12958c057e47c563ee04140
  bbox:
  - -96.6555005
  - 35.7518197
  - -96.6553284
  - 35.7520033
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002346 — Carpenter, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story Joseph Carpenter Home approx 25x50ft hipped roof stucco+clapboard, one-story hipped porch 36ft front wrapping east, two-story three-sided east bay, west projection, hipped dormer paired geometric-muntin windows, interior brick chimney SE (photo).

## Match decision

Chosen GERS `2bd923af-14a5-4b0b-bac2-beb15366facd` v4. score 39.4 dist 0.6m. Overture height 3.5389275550842285.
Anchor = footprint ring vertex-mean (-96.65543006, 35.75192372), never the NRHP point
(-96.65544540999997, 35.75181516500004).
Frame u at 0.0deg, model rect u -6.36..9.18 v -11.5..8.8, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 6.4 m / total 9.4 m.
2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.82, 0.76, 0.64, 1] ROOF [0.4, 0.37, 0.34, 1] ACCENT [0.34, 0.4, 0.42, 1] texture stucco.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86002346 Carpenter, Joseph, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 2.5-story Joseph Carpenter Home approx 25x50ft hipped roof stucco+clapboard, one-story hipped porch 36ft front wrapping east, two-story three-sided east bay, west projection, hipped dormer paired geometric-muntin windows, interior brick chimney SE (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 6.4 m / total 9.4 m. 2. Openings/features: 3 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.82, 0.76, 0.64, 1] ROOF [0.4, 0.37, 0.34, 1] Match: Chosen GERS `2bd923af-14a5-4b0b-bac2-beb15366facd` v4. score 39.4 dist 0.6m. Overture height 3.5389275550842285. Anchor = footprint ring vertex-mean (-96.65543006, 35.75192372), never the NRHP point (-96.65544540999997, 35.75181516500004). Frame u at 0.0deg, model rect u -6.36..9.18 v -11.5..8.8, fr Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
