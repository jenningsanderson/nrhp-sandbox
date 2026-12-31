---
nrhp_ref: 90001848
name: Eagle Mountain House
state: new-hampshire
county: carroll
city: Jackson
address: Carter Notch Rd. N of jct. with NH 16A
gers_id: 6cad9981-63a5-46fa-b4c0-cf6cf0619167
overture_version: 1
status: finished
lon: -71.1854427
lat: 44.1563615
eave_height_m: 11.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001848.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001848.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001848
sculpt: sculpt.py
anchor:
  lon: -71.1854427
  lat: 44.1563615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f00000042afe4cfdccb51c032964451fb134640969c6e34dbcb51c0f28414f2f71346400437f7fcd5cb51c013776110fd1346404e041665dbcb51c0438ead67081446406cc19ceadacb51c06792a2df0814464001f73c7fdacb51c0a8dd544909144640b4fa3438dbcb51c0429ce2cc0a1446400167ce9fdbcb51c0e90e62670a14464036a8a21ddccb51c0720c12ec091446409a7ee431decb51c0b15fc1470e144640d42e0153e1cb51c083e794360b144640706c2c17e0cb51c0cc71b8a00814464063d57b85e0cb51c0cce781340814464046353685dfcb51c08c74f51906144640b261f2abdecb51c0388a07ef061446407c7c4276decb51c050429f7e061446404c0c1357dfcb51c0687000a2051446401da21babdecb51c069a44a3904144640c3c6ab62e0cb51c094fb1d8a0214464093286a1fe1cb51c093f5e516041446402c5789c3e3cb51c047c0328001144640dfd68283e2cb51c02a0f1ce1fe134640fd76c883e3cb51c0c08c73e5fd1346400fa03ab1e2cb51c0f0e8352cfc134640a57fee70e0cb51c0cb4e9a61fe134640c398993ee0cb51c08a03e8f7fd1346409a643fe6decb51c042db2049ff134640c459b67bdecb51c0308ad46afe1346402be917dbdacb51c09443d5f901144640ea2dd450d9cb51c0e91f8ebffe13464042afe4cfdccb51c032964451fb134640
  bbox:
  - -71.1857766
  - 44.1560042
  - -71.1849358
  - 44.1566858
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001848 — Eagle Mountain House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1916/1929 Colonial Revival hotel 3.5-story, U-plan, east front lateral to Carter Notch Rd, clapboard stone foundation, gable roof pedimented pavilion gables + shed dormers, asbestos/metal roof, 5 brick chimneys, 2/1 sash regular, 1-2 story verandah ~220x10ft east + wrap north, porte-cochere at north pavilion entrance, two 3.5-story cross-gable rear wings. Photos viewed (distant front). Barn/garages N not modelled.

## Match decision

Chosen 6cad9981 score78.9 name 'The Eagle Mountain House & Golf Club' polygon-overlap1.00 dist9.6m 1988.9m2 U-plan; confident.
Chosen GERS `6cad9981-63a5-46fa-b4c0-cf6cf0619167` v1, score 78.9, dist 9.6 m,
area 1988.9 m², sources OpenStreetMap. Identity: confident.
Anchor = footprint ring vertex-mean (-71.1854427, 44.1563615), never the NRHP point
(-71.18572456484434, 44.156541238054224).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 124.6°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 11.5 m / total 15.0 m. Eave 11.5m/ridge 15.0m 3.5-story + verandah 220ft in footprint length; floors=5 in Overture not used.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, judge HELD 3.40): verandah opened properly -- ground deck, separate lower/upper columns carrying each slab, rails both levels with entrance gap. Pavilion gables rebuilt as front+side faces with pedimented cross-gable roofs running into the main roof and pavilion windows (were solid walls on the roof). Porte-cochere columns moved under its roof (4 corner columns, deck, fascia) and the entrance door aligned beneath it. Rear cross-gable wing sides fenestrated on all faces. Regression/detail: regular 2/1 sash rhythm and floor heights matched to the front throughout.

## Judge reviews

# Judge review — 90001848 Eagle Mountain House
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Open verandah/porte-cochere properly and fenestrate rear cross-gable wings
footprintProblem: none
U-plan 3.5-story hotel, long east verandah, pavilion gables, shed dormers and 5 chimneys present; exact-name polygon identity.
Pavilion gables sit as walls on roof; porte-cochere columns misplaced; wing sides largely blank.
Window rhythm regular on front; distant photo limits detail check.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Pavilion gables still read as roof boxes rather than pedimented cross-gables
footprintProblem: none
Verandah opened with separate lower/upper columns and rails, porte-cochere columns under its roof with aligned entrance, rear cross-gable wing sides fenestrated.
Regular 2/1 rhythm and floor heights matched to front; U-plan, dormers and 5 chimneys kept. Improvement +0.40 over prior 3.40.
