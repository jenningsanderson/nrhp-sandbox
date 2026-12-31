---
nrhp_ref: '82002323'
name: Gov. William T. Watson Mansion
state: delaware
county: kent
city: Milford
address: 600 N. Walnut St.
gers_id: fb23bc1f-bbc3-4f3c-99b5-3806cd4c14ca
overture_version: 4
status: finished
lon: -75.42915550909092
lat: 38.92008536363637
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002323
anchor:
  lon: -75.42915550909092
  lat: 38.92008536363637
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009a1139d876db52c0db2ad20ec9754340bd74eed176db52c0a0d0a1c2c7754340bcde477f79db52c0f3a0eaa1c77543401be7806e79db52c025d5d237c4754340a5fed53e78db52c0078e1546c475434040c39b3578db52c0b439ce6dc275434094c72eac76db52c07fb04280c27543404ceabaa676db52c0e47beb68c1754340ee2cd56075db52c05cf40478c1754340e239008775db52c0e662c21ec97543409a1139d876db52c0db2ad20ec9754340
  bbox:
  - -75.4292906
  - 38.9199649
  - -75.4290392
  - 38.9202002
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: e7e658e8-bd0f-4c4a-8cd9-0114e031b611
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002323 — Gov. William T. Watson Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text: "brick building with Neo-Classic features... 2-story, 5-bay, center-hall... foundation is raised... full front porch, with wings to each side... massive round wooden Doric columns, with contrasting square wood balusters... wings have hip roofs with extended overhangs... roof is pierced with four dormers, chimney extends past the roof ridge... entrance flanked with pilasters, sidelights, and a transom... Palladian window." Photos: mansion front/side with wraparound porch; carriage house photos excluded.
No Mapillary used; NPS text/photos sufficient (cache-K6).

## Match decision

REASSIGNED: top candidate bb82d7c5 (score 38.2, dist 1.8 m, area 62.9 m2, 10.5x6.4 m) rejected — far too small for a 5-bay mansion, reads as an outbuilding near the street. Chosen fb23bc1f: score 36.8, dist 3.2 m, area 391.4 m2, height 5.68 m, outline = main block + front porch/wings. Identity confident by size/plan/address side. Footprint oversize (porch wings included), main block inset accordingly.
NRHP point [-75.42932583399994, 38.92012261000008] (never the anchor). Anchor = footprint ring
vertex-mean (-75.4291555, 38.9200854), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/dormers per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porch/chimneys as documented.

Form: Brick Neo-Classical mansion, raised foundation, full Doric-column porch with hip wings, hip roof + 4 dormers, Palladian window, tall chimney.
Heights: eave 7.0 m, total 11.4 m. Eave 7.0 m, hip ridge 10.5 m, chimney 11.4 m from Photos (raised foundation + 2 tall stories); Overture height 5.68 m is below eave, unused.
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Porch-wing extent inferred from outline/photo; rear openings inferred; outbuildings excluded; anchor unverified.

## Judge reviews

# Judge — 82002323 Gov. William T. Watson Mansion (KJ12, separate critical judge, did not sculpt)
Final scores: 3.5/3.5/3.5/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Porch wings are merged into one full-width hip slab instead of a stepped central porch with distinct side wings.
footprintProblem: too-big
Justification: Massing/roof 3.5 — raised 2-story brick block and broad hip roof correct; porch/wing stepping flattened. Openings/bays 3.5 — regular 5-bay facade, centre entrance, Palladian triple above, four dormers; side/rear rhythm inferred. Features 3.5 — massive round columns, balustrade, pilasters, cornice and ridge chimney present; wing overhang distinction weak. Materials/color 4.0 — brick walls, grey hip roof, pale trim match text/photos. Footprint fit 3.0 — 391 m2 outline includes porch wings, model inset/underfills it, but plan extent and orientation are plausible.
Identity: Confident by reassignment — 62.9 m2 top candidate correctly rejected as carriage-house/outbuilding scale; chosen 391 m2 block at 600 N. Walnut fits 5-bay mansion, carriage house excluded.
