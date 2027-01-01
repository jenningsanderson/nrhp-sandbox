---
nrhp_ref: '80003281'
name: Braniff Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 324 N. Robinson St.
gers_id: ce46b4e5-a834-444a-b252-8d45308cd45d
overture_version: 2
status: finished
held_reason: null
lon: -97.51611436
lat: 35.4706149
eave_height_m: 36
total_height_m: 37
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003281
sculpt: sculpt.py
anchor:
  lon: -97.51611436
  lat: 35.4706149
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001b74f85a066158c067cd340642bc414072db638e0a6158c0de73603942bc4140243e1cc90a6158c02c0e677e35bc4140675023e3076158c0c19f2b5b35bc4140d2623abe076158c058a2fd593dbc414038e9c770066158c04c6a0d4a3dbc41401b74f85a066158c067cd340642bc4140
  bbox:
  - -97.5162833
  - 35.4703783
  - -97.5160129
  - 35.470771
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 80003281 — Braniff Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ten-story buff-brick/limestone neoclassical, 150x87 ft; lower two floors limestone with engaged quasi-Corinthian columns, architrave/cornice/dentils; upper bays paired windows with limestone spandrels; top medallions and projecting cornice.

## Match decision

Chosen GERS `ce46b4e5-a834-444a-b252-8d45308cd45d` v2, score 58.1, dist 6.9 m,
area 804.6 m², candidate name 'Braniff Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.51611436, 35.47061490), never the NRHP point
(-97.51615578999997, 35.47083063500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.4×24.5 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 9 front bays, 5 side bays, 10 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,baseband,columns); sign lettering not modelled.

Heights eave 36 m / total 37 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80003281 Braniff Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ten-story buff-brick/limestone neoclassical, 150x87 ft; lower two floors limestone with engaged quasi-Corinthian columns, architrave/cornice/dentils; upper bays paired windows with limestone spandrels; top medallions and projecting cornice. Model: 1. Massing: footprint-rooted 43.4×24.5 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 9 front bays, 5 side bays, 10 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,baseband,columns); sign lettering not modelled. Match: score 58.1, dist 6.9 m, area 804.6 m², candidate name 'Braniff Building', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.51611436, 35.47061490), never the NRHP point (-97.51615578999997, 35.4708306350000 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (18 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
