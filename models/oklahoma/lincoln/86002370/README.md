---
nrhp_ref: '86002370'
name: Hughes, George, House
state: oklahoma
county: lincoln
city: Stroud
address: 308 W. Fifth St.
gers_id: 5ec63b3b-946f-414d-a618-64cc6a3bfae3
overture_version: 1
status: finished
held_reason: null
lon: -96.65684988
lat: 35.75089363
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002370
sculpt: sculpt.py
anchor:
  lon: -96.65684988
  lat: 35.75089363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000367bfbce0a2a58c0755ebe501be041408a0c61eb082a58c057e9ee3a1be041408af557d9082a58c02068603f1fe041406c0487bc0a2a58c0d29c06561fe04140367bfbce0a2a58c0755ebe501be04140
  bbox:
  - -96.6569097
  - 35.750831
  - -96.6567901
  - 35.7509563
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

# 86002370 — Hughes, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story George Hughes Home approx 28x28ft hipped roof clapboard, Craftsman porch four square brick columns tapered wood posts, one-story hipped bay+exterior brick chimney west, 3/1 windows, stained glass square (photo).

## Match decision

Chosen GERS `5ec63b3b-946f-414d-a618-64cc6a3bfae3` v1. score 90.0 dist 0.0m. Overture height None.
Anchor = footprint ring vertex-mean (-96.65684988, 35.75089363), never the NRHP point
(-96.65680068099994, 35.75085001300005).
Frame u at 0.0deg, model rect u -5.4..5.4 v -6.92..6.93, front N.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 6.2 m / total 9.0 m.
2. Openings/features: 4 front bays, 3 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.86, 0.82, 0.74, 1] ROOF [0.42, 0.38, 0.34, 1] ACCENT [0.52, 0.3, 0.24, 1] texture clapboard.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86002370 Hughes, George, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story George Hughes Home approx 28x28ft hipped roof clapboard, Craftsman porch four square brick columns tapered wood posts, one-story hipped bay+exterior brick chimney west, 3/1 windows, stained glass square (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 6.2 m / total 9.0 m. 2. Openings/features: 4 front bays, 3 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.86, 0.82, 0.74, 1] ROOF [0.42, 0.38, 0.34, 1 Match: Chosen GERS `5ec63b3b-946f-414d-a618-64cc6a3bfae3` v1. score 90.0 dist 0.0m. Overture height None. Anchor = footprint ring vertex-mean (-96.65684988, 35.75089363), never the NRHP point (-96.65680068099994, 35.75085001300005). Frame u at 0.0deg, model rect u -5.4..5.4 v -6.92..6.93, front N. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
