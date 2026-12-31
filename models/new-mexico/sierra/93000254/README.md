---
nrhp_ref: '93000254'
name: Hillsboro High School
state: new-mexico
county: sierra
city: Hillsboro
address: Jct. of Elenora St. and First Ave., SE corner
gers_id: a4e121cf-3c31-4ac1-ae44-ae251b2e5a18
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.56820002
lat: 32.91932688
eave_height_m: 4.6
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000254
sculpt: sculpt.py
anchor:
  lon: -107.56820002
  lat: 32.91932688
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000024ca83995be45ac0ed478ac8b075404036bc0ff65ce45ac047938b31b0754040f459547a5ce45ac0489ffb17ad754040b8f3b3475ee45ac0783d3d5bac754040e746a2e15ee45ac05f7935e5af754040ab6dd45460e45ac0833bab60af75404070cbec985fe45ac0d879c0e1aa754040110e07535ee45ac02bd43f2dab754040d65416855de45ac0ec8090d1a675404024ca83995be45ac0bcb43c6aa7754040541d72335ce45ac03dc967c3ab75404025e428e55ae45ac0aec6c848ac75404024ca83995be45ac0ed478ac8b0754040
  bbox:
  - -107.5683796
  - 32.9191534
  - -107.5680478
  - 32.9194575
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000254 — Hillsboro High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1922 Mission-style flat-roofed adobe/cement-stucco school, U-plan around north-open patio: two classroom blocks (banks of 4 4/4 windows north+south), auditorium 62x35ft extending south beyond classrooms, small principal office in front of auditorium, triangular parapets over auditorium center and classroom entrances with slim arched louver openings, arched double doors, concrete parapet caps, terraced stone walls/steps. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `a4e121cf-3c31-4ac1-ae44-ae251b2e5a18` v2, score 13.8, dist 47.0 m,
area 479.2 m², name 'Hillsboro Community Center', evidence ["name-sim 0.55 'Hillsboro Community Center'"].
REASSIGNED: top candidate (256m2 rectangle at NRHP point) rejected, too small/regular for U-plan school; chosen 479.2m2 Y/U footprint named 'Hillsboro Community Center' (school's documented current use) dist47m, whose patio notch + south auditorium stem match Section 7 plan. Same footprint was Sullivan House top candidate and is rejected there. Provisional pending coordinator confirmation of point offset.
Anchor = footprint ring vertex-mean (-107.56820002, 32.91932688), never the NRHP point
(-107.56764663899997, 32.91961263500008).
Footprint problem: reassigned U footprint; NRHP point offset ~47m; provisional.

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.01×29.25 m plan on footprint axes
   (u at -63.8°, front at +v), flat roof, eave 4.6 m / total 6.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: office block, parapet, arched louver, caps, terrace steps.

Heights: Classroom eave 4.6/auditorium parapet total 6.0m from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

X-shaped pitched/fan roofs deleted: U-plan of three flat-roof parapeted masses (classroom wings + taller auditorium, north patio notch); triangular parapets with arched louver over auditorium and both classroom entrances; banks of 4 classroom windows, arched double doors, steps, stone terrace bands.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Triangular parapets rebuilt as solid stepped masses (auditorium to 7.42m, classroom entrances) with slim arched louvers on their faces; concrete parapet caps and terraced stone walls added; window banks enlarged as box openings. Provisional 47m reassignment unchanged/flagged.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
