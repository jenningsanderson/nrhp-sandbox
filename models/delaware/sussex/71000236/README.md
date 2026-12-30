---
nrhp_ref: '71000236'
name: Old Sussex County Courthouse
state: delaware
county: sussex
city: Georgetown
address: S. Bedford St.
gers_id: 2abb47de-7779-4b3a-83d8-47310d68e2be
overture_version: 2
status: finished
lon: -75.385256675
lat: 38.6893088
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000236
anchor:
  lon: -75.385256675
  lat: 38.6893088
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010cd3cb9a6d852c0fa8b8f053b5843409865f448a8d852c0f266c3503d584340745bc75da9d852c0594c11853b584340b6227bcea7d852c06071dd393958434010cd3cb9a6d852c0fa8b8f053b584340
  bbox:
  - -75.3853373
  - 38.6892464
  - -75.385176
  - 38.6893712
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: bd9b7b32-1de3-4488-a350-306b6976d918
  judge_agent: 3b092d74-7a16-433c-a136-56942da6cb17
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000236 — Old Sussex County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence
Section 7: "two story and attic frame structure, of five bay width, sheathed in bold cypress shingles", late Georgian, moved 1837 from The Circle to South Bedford Street. Exterior photo (Photos p.3, May 1967): steep shingled gable, two end chimneys, five upper front windows, one-storey bracketed porch over left/centre front, shingle walls. Interior stair photo not modelled.
## Match decision
REASSIGNED. Top 4133076d (90.0, point-in, 273.4 m2, 20.0x13.7 m) rejected as too large/low for the documented five-bay house-like building. Chosen named 2abb47de "Old Sussex County Courthouse" (25.0, 60.1 m, 94.2 m2, 11.3x8.3 m): exact name, five-bay size, 10 S. Bedford St. identity corroborated by Delaware Public Archives marker page. Brick courthouse/hotel candidates rejected by name/size. Identity confident by name+size; NRHP point is in the rejected footprint, anchor unverified.
## Stages
1 massing: 11.3x8.3 m block, steep gable, front porch roof. 2 openings: five-bay front, centre door, gable-end windows incl. attic, porch posts/deck/steps. 3 materials: weathered cypress-shingle palette/courses, dark shingle roof, end chimneys, cornice/belt bands, porch brackets.
Uncertainties: porch extent/door bay from one 1967 photo; post-1976 restoration changes (porch/cupola) not in nomination, not modelled. No Mapillary used.
Heights: eave 6.0 m, total 8.6 m. Eave 6.0/ridge 8.6 m from 2-storey+attic photo proportion over 8.3 m depth; Overture height 5.11 m noted, below eave, not used.
Chosen footprint: 94.2 m2, score 25.0, dist 60.1 m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Old Sussex County Courthouse, class None.

## Judge reviews

# Judge review — 71000236 Old Sussex County Courthouse

Independent judge (did not sculpt). Evidence: nomination Text Section 7, Photos exterior
p.3 (May 1967) + form p.4, README/sculpt.py, own render of candidate.gltf
(judge-scratch-A3/render-71000236.png; render script ignores wall texture, so colour
judged from sculpt.py WALL/TEXTURE).

Final scores: 4/4/3.5/3.5/4 = 3.8
Verdict: PASS
Largest discrepancy: Porch roof is a plain shed slope; photo shows a hipped porch roof, and the porch/deck protrude ~1.9 m beyond the footprint outline.
footprintProblem: none

- Massing/roof 4: 11.3x8.3 m two-storey-and-attic block, steep gable (eave 6.0/ridge 8.6 m), one-storey porch over left/centre front — matches Section 7 five-bay frame structure and photo proportions; depth slightly generous vs photo.
- Openings/bays 4: five upper front windows, centre door with flanking lower windows, gable-end windows incl. attic — regular rhythm as photographed; attic window on both gable ends is unverified (photo gable shows none clearly).
- Features 3.5: end chimneys, porch posts/brackets/deck/steps, cornice and belt bands present; porch roof form wrong (shed vs hip) and brackets simplified.
- Materials/color 3.5: weathered brown-grey shingle palette with course bands and dark shingle roof; texture is clapboard, not bold cypress shingles, and courses are sparse.
- Footprint fit 4: model walls fill the named footprint exactly; only porch/steps sit outside the outline.
- Identity: confident — chosen footprint is named "Old Sussex County Courthouse", size fits five bays, and the rejected point-in footprint (273 m2) is far too large for the photographed building. Note tension: photo form says facade taken from the northeast while the model front faces SW (+v, toward S. Bedford St. from the east side); street/sidewalk in the photo foreground supports the model's street-facing front, but the caption conflict is unresolved.
