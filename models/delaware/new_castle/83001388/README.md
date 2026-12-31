---
nrhp_ref: '83001388'
name: Carpenter-Lippincott House
state: delaware
county: new_castle
city: Centreville
address: 5620 Kennett Pike
gers_id: e7da367f-4c1d-425a-9829-950de836ca7f
overture_version: 1
status: finished
lon: -75.616729475
lat: 39.8181837625
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001388
anchor:
  lon: -75.616729475
  lat: 39.8181837625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005cb9cd0a7be752c090b6966eb7e84340270b04a678e752c05422e417b9e843407b51161978e752c09c1c99a2b7e8434077e2cd7575e752c01e51a1bab9e84340b72ae4a576e752c0c9d00c3dbde8434016e8c9eb77e752c0edda3928bce8434099ddee4078e752c00b0852cebce84340854ce8e47be752c0b33e8adfb9e843405cb9cd0a7be752c090b6966eb7e84340
  bbox:
  - -75.6169369
  - 39.8180979
  - -75.6165442
  - 39.8182751
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 83001388 — Carpenter-Lippincott House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text: 'three-story, stuccoed stone structure...c.1840. Consisting of two, well-defined rectangular blocks, the main block is surmounted by a square cupola on its low-hipped roof with projecting eaves'; third-floor windows 2/3 second-floor size, paired brackets; second floor louvered shutters; 'Surrounding the first floor is an enclosed porch with cast iron lattice work'; 1-story frame garage behind (second contributing building, not in footprint - not modelled). Photos: main block+wing facing south, enclosed glazed porch, cupola; principal facade doorway with cast-iron lattice.

Match decision: Top candidate: exact name, score 62.9, dist 2.1 m, area 367.0 m2. Two offset rectangles in 27-deg frame: NE main block, SW wing; SE enclosed porch strip.
Identity confidence: confident - exact name + two-block plan. Chosen GERS e7da367f-4c1d-425a-9829-950de836ca7f v1,
score 62.9, dist 2.1 m, area 367.0 m2,
Overture height None, name 'Carpenter-Lippincott House', evidence ['dist 2.1m', "name-sim 1.00 'Carpenter-Lippincott House'"].
NRHP point [-75.61661712399996, 39.81829429700008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.616729475, 39.8181837625), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: 3-story Italianate stuccoed-stone main block, low hip + square cupola, projecting eaves/brackets, SW wing, enclosed cast-iron lattice porch first floor.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   porches/chimneys/dormers as documented.

Heights: eave 9.6 m, total 13.2 m. Three-story main block: eave 9.6 m, low-hip ridge 11.2 m, square cupola to 13.2 m; wing eave 8.6 m. No Overture height.
Uncertainties: Garage (2nd contributing) separate footprint candidate west, excluded; cupola window count from photo approx; rear openings inferred.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge NJ22 — 83001388 Carpenter-Lippincott House

Final scores: 3.5/3.0/3.5/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Facade bay count is over-regularised (4 bays main + 3 wing vs c.3+2 in photo) and no principal door is modelled in the enclosed porch front.
footprintProblem: none

Justification: Massing/roof 3.5: two offset rectangular blocks, low-hip roofs with projecting eaves and square cupola match south photo, though blocks read as one long facade. Openings/bays 3.0: smaller 3rd-floor windows and glazed enclosed-porch openings present, but bay counts exceed photo and porch glazing is sparse/oversized. Features 3.5: cupola with windows/pyramid cap, eave brackets and full-length enclosed porch present; cast-iron lattice and louvered shutters absent, cupola low. Materials/color 3.5: WALL stucco palette [0.92,0.90,0.84], texture averages (235,229,217), dark roof baseColorFactor [0.28,0.29,0.31]; dark shutters/trim contrast missing (wall has baseColorTexture, no baseColorFactor). Footprint fit 4.0: 367 m2 two-block footprint plus porch strip fits; separate garage correctly excluded.

Identity: Confident: exact Overture name, 2.1 m distance, two-block plan and cupola converge.
