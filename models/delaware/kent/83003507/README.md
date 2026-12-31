---
nrhp_ref: '83003507'
name: Voshell, John M., House
state: delaware
county: kent
city: Smyrna
address: E of Smyrna
gers_id: 3290838a-0a3e-4bf1-b090-2156b25a1dcc
overture_version: 2
status: finished
lon: -75.518196375
lat: 39.30151195
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003507
anchor:
  lon: -75.518196375
  lat: 39.30151195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae9b525e2be152c0ec0786bd9aa64340c69569ea2be152c096e8d1f995a643405c78b9e328e152c07e92962595a643400fde0d5828e152c0d5b14ae999a64340ae9b525e2be152c0ec0786bd9aa64340
  bbox:
  - -75.5183054
  - 39.3014266
  - -75.5180874
  - 39.3015973
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003507 — Voshell, John M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

John M. Voshell House (west side Route 9, E of Smyrna), after 1848. Evidence: NPS Text Sec.7 + Photos 1,3 viewed. 5-bay 2-story brick house, L-shaped, faces south, center hall, rear service wing, 9-course common bond throughout, 6/6 sash with dark shutters, plain Federal entrance 4-panel door + transom, Greek Revival facade porch/portico with square recessed-panel columns and flat roof, heavy Italianate cornice/wide overhang without brackets, interior end chimneys, recent enclosed 1-story porch filling the L (Photo 3, glazed). MATCH: top candidate chosen, exact Overture name, point-in-footprint, score 106.2, dist 0.0 m, area 265.1 m2; footprint is a near-square ML rectangle merging main block + rear wing + enclosed porch + portico, decomposed accordingly. 535.5 m2 candidate north is modern farm buildings, rejected. Anchor unverified.
Frame u at -10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident — chosen GERS 3290838a-0a3e-4bf1-b090-2156b25a1dcc v2,
score 106.2, dist 0.0 m, area 265.1 m2,
Overture height 4.869226932525635, name 'John M. Voshell House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'John M. Voshell House'"]. NRHP point [-75.51828502399997, 39.30147853300008] (never the anchor).
Anchor = footprint ring vertex-mean (-75.518196375, 39.30151195), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.0 m. Main eave 6.4/ridge 9.5 m, chimneys 10.0 m from Photos 1,3 (2-story, heavy Italianate cornice); rear wing eave 5.6/ridge 8.1, enclosed porch 3.1 m. Overture height 4.87 m is below eave, not used.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched openings.

## Uncertainties

Square footprint oversize for main block alone; main/wing/enclosed-porch split inferred from L-plan text + Photo 3; portico reaches footprint south edge; unseen west/rear openings follow bay rhythm.

## Judge reviews

# Judge — 83003507

Final scores: 3.5/4.0/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Near-square merged footprint decomposed by inference; full-square pale plinth slab and enclosed-porch volume read as a patio rather than the glazed L-fill.
footprintProblem: merged

Identity: confident — exact Overture name 'John M. Voshell House', point-in-footprint, score 106.2; modern farm buildings north correctly rejected.
Massing/roof 3.5: 5-bay 2-story main block, gable roof with wide overhang, rear service wing and 1-story enclosed porch filling the L all present; proportions driven by the merged square footprint. Openings/bays 4.0: regular 5-bay 6/6 facade with centre door, dark shutters, attic pair on gable end and enclosed-porch glazing match Photos 1 and 3. Features 3.5: flat-roof portico on square columns, heavy cornice and interior end chimneys correct; plinth slab overextends. Materials/color 3.5: brick, dark shutters, pale trim; roof greyer/darker than photographed light shingles. Footprint fit 3.0: ML rectangle merges main+wing+porch+portico, split inferred but coherent. Regression/detail: bay rhythm regular, no invented ornament; chimneys correctly at gable ends.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cached NPS nomination text/photos.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
