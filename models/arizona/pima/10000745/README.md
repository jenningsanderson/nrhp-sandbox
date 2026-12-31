---
nrhp_ref: '10000745'
name: Type A at 2101 E. Water St
state: arizona
county: pima
city: Tucson
address: 2101 E. Water St
gers_id: b75b38ae-25df-4079-be46-b41260b7761a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 31.6 nearest assumptive; Photos not digitized,
  text-only evidence'
lon: -110.941262
lat: 32.25281833
eave_height_m: 3.4
total_height_m: 3.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000745
sculpt: sculpt.py
anchor:
  lon: -110.941262
  lat: 32.25281833
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008c81751c3fbc5bc0b24ae9995e2040408c81751c3fbc5bc05bcf108e592040408121ab5b3dbc5bc05bcf108e592040408121ab5b3dbc5bc05f24b4e55c204040b796c9703cbc5bc05f24b4e55c204040b796c9703cbc5bc0b24ae9995e2040408c81751c3fbc5bc0b24ae9995e204040
  bbox:
  - -110.941352
  - 32.252733
  - -110.941189
  - 32.252887
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 31.6 nearest assumptive; Photos
    not digitized, text-only evidence'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000745 — Type A at 2101 E. Water St

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

Joesler Type A 1940 Sonoran Revival rectilinear house, L-shaped entry facade with concrete terrace in L, buff painted stucco-clad concrete-tile walls, flat asphalt roof modest corbelled parapet cap, multi-pane steel casements stucco sills, stepped knee walls, later metal porch roof on wood post, carport at east end, rear bedroom wing projecting north at east end (original 840sqft + additions). Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `b75b38ae-25df-4079-be46-b41260b7761a` v2, score 31.6, dist 8.4 m,
area 201.8 m², sources OpenStreetMap, Microsoft ML Buildings. identity_held: score 31.6 (<34), dist 8.4m nearest, area 201.8m2; 130.6m2 candidate 10m west rejected as neighbouring Water St house (Type A on NE corner Olsen/Water, chosen centre east of point), assumptive nearest<=25m.
Second candidate: score 30.0, dist 10.0 m, area 130.6 m², GERS 688a6b43-622b-47e4-ba6b-dc63d70ab6fb.
Anchor = footprint ring vertex-mean (-110.94126200, 32.25281833), never the NRHP point
(-110.94140925499994, 32.25267499300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 14×13 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): true L entry facade with terrace filling L notch attached to both walls (stepped knee walls, porch roof on posts, entry from terrace), carport attached east with edge beam/posts/driveway slab; identity_held unchanged; regression: flat parapet cap/buff stucco/casements retained.

Palette WALL=[0.86, 0.77, 0.62, 1]; ROOF=[0.64, 0.61, 0.56, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; texture "stucco" — from documented
materials in Evidence. Heights eave 3.4 m / total 3.7 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 10000745 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest (score 31.6, 8.4 m, rival 10 m west); L-entry terrace/carport read detached
footprintProblem: none

Critique: Flat asphalt parapet roof with corbelled cap band, buff stucco, L terrace with knee walls, later porch roof on post, east carport and rear wing match text; steel casements regular but sparse. Footprint capped for identity uncertainty.

Regression/detail check: No invented dormers/chimneys/signage; openings regular. Carport posts/slab are documented but visually float.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest (score 31.6, 8.4 m, rival 10 m west) caps footprint
footprintProblem: none

Critique: True L entry facade with terrace filling notch attached to both walls, stepped knee walls, porch roof on posts, entry steps, and east carport now attached with edge beam/posts/slab; flat parapet cap and buff stucco retained, casements regular but sparse/sharded. Identity cap kept.

Regression check: Regression vs stage-3: terrace/carport no longer float or read detached; no invented dormers/chimneys/signage, opening rhythm regular.
