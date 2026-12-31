---
nrhp_ref: 90000387
name: Second Free Baptist Church
state: new-hampshire
county: belknap
city: Alton
address: Main St., S of Church St.
gers_id: 5b6e21ff-d3e0-4bbc-9e42-f7f3e8d3329c
overture_version: 2
status: finished
held_reason: null
lon: -71.22019436000001
lat: 43.454981329999995
eave_height_m: 5.8
total_height_m: 20.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000387
sculpt: sculpt.py
anchor:
  lon: -71.22019436000001
  lat: 43.454981329999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cb85cabf16ce51c09e1a796a3fba454000f5b06117ce51c0d3b7713040ba45400b9a965819ce51c0ec472f0f3eba454094f36a2519ce51c070e4cb553dba4540fed137691ace51c0c34483143cba45401762f54718ce51c01322855737ba454054df9e8c16ce51c0a1d634ef38ba4540779bdc9417ce51c0b221495a3bba4540e3cdd02e15ce51c0c36c5dc53dba454090e3e20316ce51c0396975cd3fba4540cb85cabf16ce51c09e1a796a3fba4540
  bbox:
  - -71.220362
  - 43.4548139
  - -71.2200429
  - 43.4550839
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c2da68ff-235b-4664-9f42-52e2b6b5d0d5
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000387 — Second Free Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF)

1853-54 Italianate church, NE gable front to Main St: main block flush-boarded front/clapboard sides, bracketed box cornice, front side bays tall frames 6/6 sash below louvred blinds above, 3 tall 16/16 windows each lateral facade; tall 3-storey square tower projecting centre front, double doors+transom, very tall triple louver front, double louvers other sides, Gothic-arch parapet with quatrefoil projections, tall pyramidal spire with knob; rear organ+rear shed additions; 1.5-storey chapel wing SE, hip SE/gable NW, double 4/4 windows, exterior brick chimney SE end, small closet+vestibule on street facade. Text read; photo render incomplete.

## Match decision

confident: top score 39.2 dist 0.8m (margin over 18.2), 370.6m2 L-outline = main+chapel+rear additions. Chosen GERS `5b6e21ff-d3e0-4bbc-9e42-f7f3e8d3329c` v2, score 39.2,
dist 0.8 m, area 370.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.22019436000001, 43.454981329999995), never the NRHP point
(-71.22006337299996, 43.455049528000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower per nomination (u at -57°).
2. Openings/features: doors, sash/louver rhythm per Section 7/photos.
3. Refinement: cornices/bands, chimneys, porch/steps, shutters/dormers as documented.

White clapboard, dark roof, dark glazing/shutters. Heights eave 5.8 m /
total 20.0 m from nomination form and photo proportion. Unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 90000387 Second Free Baptist Church
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Model Gothic-arch parapet/quatrefoils and chapel hip/gable junction more precisely.
footprintProblem: none
Italianate gable church, tall front tower/spire, SE chapel and rear additions match L footprint.
Front louver/sash bays, three lateral windows, tower triple/double louvers and chapel double windows follow text.
Bracketed cornice, spire knob and exterior chimney present; photo render incomplete, Section 7 based.
Confident top candidate with margin; footprint 4.
