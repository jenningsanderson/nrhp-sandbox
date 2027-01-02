---
nrhp_ref: '84000528'
name: Carteret County Home
state: north-carolina
county: carteret
city: Beaufort
address: NC 101
gers_id: b86acde9-1379-4421-830d-d1a079787ca1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; partial footprint piece of long building; modelled center+wings
  only, full length exceeds footprint
lon: -76.64887225
lat: 34.72860045
eave_height_m: 3.5
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000528
  wikipedia: https://en.wikipedia.org/wiki/Carteret_County_Home
sculpt: sculpt.py
anchor:
  lon: -76.64887225
  lat: 34.72860045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001afe2ec7862953c038ed73c6415d4140bbc7e3b3862953c0ea69d14c415d4140bc12375d852953c0a9609edf415d4140aa5f8ec3852953c07e1d3867445d4140506d1569872953c013f7b3b3435d41407f1fc484872953c0d7208260445d4140078a69f0882953c048ae51c5435d414049c1ae81882953c0d3cbde08415d41401afe2ec7862953c038ed73c6415d4140
  bbox:
  - -76.6489831
  - 34.7285472
  - -76.6487649
  - 34.72865
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; partial footprint piece of long building; modelled center+wings
    only, full length exceeds footprint
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000528 — Carteret County Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1914 (enlarged 1917) county poorhouse: long frame building, yellow-pine weatherboarding, one-story gable-front wings with two-story center section (hall-and-parlor plan, entrance hall/stair), dormitory rooms extending either side (20 small rooms, each door+window to porch), full-length connecting porch (~300 ft documented for full building), nine brick chimneys documented full length, infirmary extension off center section. NPS PDFs not digitized; web nomination summaries (Wikipedia/NC register summary/local history) used, cited. Footprint piece is only part of full-length building — see match.
Evidence quality: web nomination summaries (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `b86acde9-1379-4421-830d-d1a079787ca1` v4, score 35.3, dist 4.7 m,
area 160.3 m², sources Microsoft ML Buildings.
score 35.3, dist 4.7 m, area 160.3 m2 irregular piece 17.7x11.2 m; 22.3 m2 candidate at 6.3 m (score 33.7) rejected as shed/outbuilding by size, next real candidates 269.9/345.2 m2 at 15.8/17.0 m south are further building segments. Chosen piece modelled as center section + adjacent dormitory wings; full ~300 ft porch/nine chimneys exceed this footprint piece, identity/footprint held.
Anchor = footprint ring vertex-mean (-76.64887225, 34.72860045), never the NRHP point
(-76.64897426999994, 34.728507508000064).
Identity held: partial footprint piece of long building; modelled center+wings only, full length exceeds footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 14.5°, 17.7×9.0 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.

Heights eave 3.5 m / total 8.2 m inferred from documented storey
count and form (Overture height: 3.8718526363372803). Palette WALL [0.86, 0.8, 0.66, 1],
ROOF [0.4, 0.36, 0.32, 1], ACCENT [0.52, 0.3, 0.24, 1], texture wood.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — carteret/84000528 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 2.5/3/3/3.5/2 = 2.8
Verdict: HELD
Largest discrepancy: Only a 17.7 m footprint piece is modelled as a complete center+wings composition, while the documented building runs ~300 ft with 20 dormitory rooms and nine chimneys; further segments lie 15-17 m south.
footprintProblem: one-of-several

## Critique
Massing/roof: two-story center with one-story wings is the right motif but at fragment scale it reads as the whole poorhouse; infirmary extension absent. Openings: dormitory door/window rhythm along porch suggested with only four doors; rear windows and center upper windows partly inferred. Features: full-length (of fragment) porch with nine posts and five of nine chimneys present. Materials: weatherboard tan is undocumented color; brick chimneys correct. Footprint: 160.3 m2 irregular piece, score 35.3 — one segment of a long building, center depth/porch also exceed the piece.

## Regression / detail check
Regression/detail: porch posts/chimneys regular and documented in kind; no invented ornament. Silhouette misleads by completeness — label/extend toward the southern segments or model full length on a multi-piece footprint.
