---
nrhp_ref: 99001482
name: Citizens' Hall
state: new-hampshire
county: hillsborough
city: Lyndeborough
address: 13-12 Citizens' Hall Rd.
gers_id: 10e7fc9b-f069-496d-8589-1b9a57c07a1b
overture_version: 3
status: finished
lon: -71.784151025
lat: 42.879116475000004
eave_height_m: 8.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001482
sculpt: sculpt.py
anchor:
  lon: -71.784151025
  lat: 42.879116475000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000620ff162ef251c066bd18ca897045409a1b1da130f251c00d16f3188a704540db4fc6f830f251c0c26279fc837045407df43c6e2ef251c0b1c975ae837045400620ff162ef251c066bd18ca89704540
  bbox:
  - -71.784239
  - 42.8790186
  - -71.7840631
  - 42.8792144
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001482 — Citizens' Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1888-89 Stick-style two-and-a-half-story 67x40 ft post-and-beam hall perpendicular to Citizens' Hall Road, granite-block foundation, white-painted clapboard, asphalt roof. Main block 60x40 ft; two-story front (north) projection 7x38 ft holding entrance and stairs, centered double door raised above the road on wooden stairs under a peaked porch roof with ornamental stick truss and star-decorated curved braces, single 6/6 sash above and to either side of the door lighting the stairs, larger 6/6 window above the porch roof lighting the second-floor hall, hipped roof on the projection with a low cross-gable above the central second-story window, two 6/6 attic windows in the main gable above the hip. East and west elevations: 6/6 sash four-over-four at regular intervals; east door between the second and third windows under a similar small roof, west 1953 door between the second and third windows with a wooden ramp. Rear: single off-centered first-level door and single attic gable window. Two brick chimneys on the east roof slope — north chimney by the projection wall 10 ft from the east wall, south chimney about 11 ft from the south wall and 8 ft from the east wall. Photo 1 (NE view) viewed: east elevation with side door and chimneys, north front projection with porch, stairs and cross-gable.

## Match decision

Chosen GERS `10e7fc9b-f069-496d-8589-1b9a57c07a1b` v3, score 90.0, point-in-footprint, dist 0.0 m, area 258.9 m2, Overture name 'Lyndeborough Town Offices'. Confident: footprint 12.7x20.7 m = 41.6x67.9 ft against the nomination's 40x67 ft, and the plan decomposes as documented — main block v -10.34..8.24 plus the 2.1 m (7 ft) front projection strip at the north end (v 8.24..10.34), front north per Section 7. No candidate rejected — top candidate is the building; next candidate is 32 m away.
Anchor = footprint ring vertex-mean (-71.784151025, 42.879116475000004), never the NRHP point
(-71.78416858799994, 42.87912541800006).

## Model / stages / palette / heights

1. Massing: panelled main hall block on footprint axes (u at -4.6 degrees, front north), front-gable roof (eave 8.6 m, ridge 13.0 m), two-story front projection with hipped roof and low cross-gable.
2. Openings/features: centered double door, stair windows beside it, large hall window above porch roof, projection side windows, attic pair in north gable, rear attic window and off-centre door, east/west four-over-four sash with side doors between the second and third windows.
3. Refinement: granite foundation bands, stick trim bands and cornerboards, front porch peaked roof with posts/truss/stairs/rails, east door shelter roof, side-door steps, eave brackets, two brick chimneys at the Section 7 positions on the east slope.
Heights eave 8.6 m / ridge 13.0 m / total (chimney top) 13.5 m from the 2.5-story form, 14 ft hall ceiling and Photo 1 proportion; no Overture height used. Mapillary not used — NPS text/photos were sufficient. Awaiting independent judge; no judge scores claimed.

## Judge reviews

# Judge review — 99001482 Citizens' Hall
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Chimneys are near-black accent; colour them brick and add the star-decorated curved porch braces.
footprintProblem: none
Main hall, two-story north projection with hip roof and low cross-gable, and attic pair match Section 7/Photo 1.
Centred double door, stair windows, large hall window and east/west four-over-four sash with side doors are regular and correct.
Stick trim bands/cornerboards, peaked porch with truss posts, stairs/rails, east shelter roof and brackets present.
Point-in-footprint named match; 12.7x20.7 m equals the documented 40x67 ft plan almost exactly.
