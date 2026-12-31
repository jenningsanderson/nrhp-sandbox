---
nrhp_ref: '100006883'
name: American Smelting and Refining Company Southwestern Department Headquarters
state: arizona
county: pima
city: Tucson
address: 1150 North 7th Ave.
gers_id: 1e151a49-a1e2-40b3-aa8a-3a555c25fa53
overture_version: 2
status: finished
held_reason: null
lon: -110.96985917
lat: 32.23698692
eave_height_m: 9.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006883
  substitute_evidence: http://maps2.tucsonaz.gov/preservation/inventoryforms/IL_ASARCO.pdf
sculpt: sculpt.py
anchor:
  lon: -110.96985917
  lat: 32.23698692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b91d75cf15be5bc0630e828e561e404012c2fe4616be5bc00f10278b561e40404862934616be5bc010ba3ab6541e40400d05c7c015be5bc028fc08b2541e40400d05c7c015be5bc017f37343531e4040d51e9b890ebe5bc0f9abb651531e4040281df68c0ebe5bc05eb3a6c3541e4040889bf80f0ebe5bc05eb3a6c3541e4040e7ba3a110ebe5bc098c51fa0561e4040f99859950ebe5bc01b48179b561e4040221807970ebe5bc0d3c32ba4571e4040b91d75cf15be5bc0b54e5c8e571e4040b91d75cf15be5bc0630e828e561e4040
  bbox:
  - -110.9701097
  - 32.236916
  - -110.9696083
  - 32.2370496
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.1
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 4.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006883 — American Smelting and Refining Company Southwestern Department Headquarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ASARCO HQ 1964-65, third story 1971: three-story rectangular reinforced-concrete office 155x52ft, flat roof + elevator machine room, blank white stuccoed CMU east/west ends, enclosed stairwells projecting 9ft at ends, north/south 9 bays of 15ft rounded concrete columns, L-shaped cast-concrete sun shades each floor, recessed window walls with copper-plate spandrel panels above/below glazing, centre south entry. NPS PDFs not digitized; City of Tucson nomination form Section 7 used.

## Match decision

Chosen GERS `1e151a49-a1e2-40b3-aa8a-3a555c25fa53` v2, score 120.0, dist 0.0 m,
area 638.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 120.0 point-in-footprint + polygon-overlap 1.00, area 638.3m2, margin 112; documented 47.2x15.8m fits footprint bbox.
Second candidate: score 7.6, dist 32.4 m, area 1871.0 m², GERS ea45b2b8-630d-4869-98db-35c0773848c0.
Anchor = footprint ring vertex-mean (-110.96985917, 32.23698692), never the NRHP point
(-110.96986415353662, 32.23699184976608).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, modelled 47×15 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

Palette WALL [0.92, 0.9, 0.85, 1], ROOF [0.62, 0.38, 0.22, 1], ACCENT [0.13, 0.17, 0.19, 1], texture stucco — from documented
materials in Evidence. Heights eave 9.0 m / total 9.8 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100006883 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4.5/3.5/4/4/4.5 = 4.10
Verdict: PASS
Largest discrepancy: window walls render as bowtie shards between otherwise regular 9-bay rhythm
footprintProblem: none

Critique: Three-story 47x15 m block matches documented 155x52 ft, flat roof with elevator machine room, projecting end stairwells, blank ends, copper spandrel bands, sunshade slabs and centre entry. Score 120 point-in-footprint with polygon overlap. Substitute Tucson nomination evidence labelled, NPS stub.

Regression/detail check: Bay rhythm strictly regular, no invented signage/dormers; columns/shades are documented silhouette features.
