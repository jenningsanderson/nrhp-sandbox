---
nrhp_ref: '100001231'
name: Drexel House
state: arizona
county: pima
city: Tucson
address: 5535 N. Camino Real
gers_id: aa85825b-d263-4316-9080-05b31a526940
overture_version: 2
status: finished
held_reason: null
lon: -110.92765736
lat: 32.30676671
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001231
sculpt: sculpt.py
anchor:
  lon: -110.92765736
  lat: 32.30676671
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000082f1c28c5fbb5bc028df22e64827404010ee299460bb5bc02855ec7948274040288fb81160bb5bc030dc14ea44274040c955d1c460bb5bc0070143a044274040b1b7de8060bb5bc0f66d77c542274040fffb9d375fbb5bc0fb2aaf4b43274040f9275d9f5ebb5bc0337e2b233f27404059784dfe5dbb5bc0219d70653f2740402f27b2205ebb5bc08c67d0d03f274040acec71955dbb5bc03eca880b4027404094efbecf5dbb5bc01445a396412740402af74c405dbb5bc0f02609d341274040a65ab0f95dbb5bc09a722abe46274040d69ccdf45cbb5bc0cf23905c48274040d04f278f5dbb5bc0ab19637149274040a6f8533e5fbb5bc0acaf09c44627404082f1c28c5fbb5bc028df22e648274040
  bbox:
  - -110.9277813
  - 32.3066143
  - -110.9275486
  - 32.3069288
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 100001231 — Drexel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

Joesler Regional Eclectic multi-level parapet-walled flat-roof crescent-plan house; hand-applied stucco, soft curved corners, protruding vigas, steel casements with carved lintels, SW raised porch on hewn beams/corbels, east deep post-and-beam porch between two wings, small rooftop sunroom, parapets stepping down from central core. Section 7 read; Photos PDF not digitized (stub), text-only.

## Match decision

Chosen GERS `aa85825b-d263-4316-9080-05b31a526940` v2, score 90.0, dist 0.0 m,
area 382.7 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, area 382.7m2, margin 65 over 102m2 neighbour; crescent wings shrunk centred in footprint.
Second candidate: score 25.0, dist 15.0 m, area 102.2 m², GERS ceb3a116-38d3-4ac5-a3e3-83a4aca231ce.
Anchor = footprint ring vertex-mean (-110.92765736, 32.30676671), never the NRHP point
(-110.92766368799994, 32.30679464600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at -80°, modelled 30×18 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): crescent plan rebuilt as multi-point curved-corner prism wings sweeping to +v with recessed central core, east porch in crescent notch, carved lintels/vigas, pale flat roofs; regression vs stage-3: porches/sunroom/stepped parapets retained, rectilinear slabs removed.

Palette WALL=[0.90, 0.83, 0.69, 1]; ROOF=[0.84, 0.78, 0.66, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; texture "stucco" — from documented
materials in Evidence. Heights eave 4.6 m / total 7.0 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100001231 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: documented crescent plan and soft curved corners rendered as three rectilinear stepped slabs
footprintProblem: none

Critique: Stepped parapet flat roofs, central core, rooftop sunroom, both porches and vigas are present and stucco palette fits; openings are regular but sparse and steel casements/carved lintels do not read. Point-in-footprint match (382.7 m2) is strong, though masses are shrunk/centred.

Regression/detail check: No unevidenced dormers/signage/chimneys; window rhythm regular, no overlapping complexity. Silhouette lacks the crescent curve that is the identity feature.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 4/3/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: sparse openings; steel casements, carved lintels and vigas barely read and stucco walls/pale flat roofs are near-monochrome
footprintProblem: none

Critique: Crescent plan now genuinely reads: curved-corner wings sweep around recessed central core, stepped parapets, rooftop sunroom and columned east porch in the notch replace stage-3 rectilinear slabs. Text-only evidence (Photos stub); materials judged from README palette, renderer texture-blind.

Regression check: Regression vs stage-3: porches/sunroom/stepping retained, no unevidenced dormers/chimneys/signage; window rhythm regular but sparse, curved silhouette is documented, not added complexity.
