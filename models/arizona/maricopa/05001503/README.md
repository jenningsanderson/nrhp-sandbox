---
nrhp_ref: '05001503'
name: Glendale Grammar School One-room Class Building
state: arizona
county: maricopa
city: Glendale
address: 7301 N. 58th Dr.
gers_id: cf36977f-9b90-4dbf-8b91-db87bb7be5a9
overture_version: 2
status: finished
held_reason: null
lon: -112.1827098
lat: 33.54438838
eave_height_m: 3.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001503
sculpt: sculpt.py
anchor:
  lon: -112.1827098
  lat: 33.54438838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008efa35a3b00b5cc0a03ab1e2afc54040c868d3c7b20b5cc07cee04fbafc54040758181d6b20b5cc03dafc277acc5404070b378b1b00b5cc060fb6e5facc540408efa35a3b00b5cc0a03ab1e2afc54040
  bbox:
  - -112.1827904
  - 33.5443229
  - -112.1826561
  - 33.544433
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 05001503 — Glendale Grammar School One-room Class Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

One-room school just over 30ft square, brick dashed stucco, nearly flat roof deep overhangs, grouped 1/1 windows west/north, smaller high openings east/south, lattice attic vents, notched entry corner west. Text only, Photos PDF not digitized.

## Match decision

Chosen GERS `cf36977f-9b90-4dbf-8b91-db87bb7be5a9` v2, score 103.4, dist 0.0 m,
area 144.0 m², margin vs next listed candidate 69.9.
score103 point-in named Landmark Historical School Building 144m2; confident.
Anchor = footprint ring vertex-mean (-112.1827098, 33.54438838), never the NRHP point
(-112.18275220699996, 33.54440989400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

Heights eave 3.6 m / total 4.1 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.88, 0.82, 0.72, 1], roof [0.8, 0.77, 0.7, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 05001503 Glendale Grammar School One-room Class Building

Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: text-only evidence: lattice attic vents and notched entry corner not clearly legible
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Photos not digitized, text-only judging labelled honestly. Near-square one-room block, nearly flat deep-overhang roof, grouped large windows on two sides versus smaller high openings on other two, entry door/steps and trim band match Section 7. Openings bowtie but differentiation is correct. Palette from sculpt.py/README: pale dashed-stucco brick, pale flat roof cap, dark glass.

Regression/detail: flat roof pale/overhanging, no roofless range, no floating openings, band trim not accent-black, no unevidenced chimney/dormer/signage. Footprint 4: confident point-in named footprint, score 103.4, margin 69.9.
