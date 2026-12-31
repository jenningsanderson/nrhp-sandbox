---
nrhp_ref: 07000913
name: Santa Fe Depot
state: oklahoma
county: love
city: Marietta
address: 101 SE Front
gers_id: 020f69cc-8b1b-4386-ae26-5e9d67b61fa7
overture_version: 4
status: held
held_reason: 'identity_held: assumptive nearest-footprint match (23.3 m, score 16.7);
  footprint shorter than nomination 90 ft length; awaiting judge'
lon: -97.11679095
lat: 33.93677635
eave_height_m: 4.2
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000913
sculpt: sculpt.py
anchor:
  lon: -97.11679095
  lat: 33.93677635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f858558a784758c08e469968ebf74040cd188b4b7a4758c0cf35278aebf7404009032a777a4758c002a4912ae5f740403343f4b5784758c0c0b40309e5f74040f858558a784758c08e469968ebf74040
  bbox:
  - -97.1168497
  - 33.9366771
  - -97.1167322
  - 33.9368756
publishable: false
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: assumptive nearest-footprint match (23.3 m, score 16.7);
    footprint shorter than nomination 90 ft length; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000913 — Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1913 single-story Mission/Spanish Colonial Revival Santa Fe depot, ~28x90 ft, red brick lower/stucco upper ends with brick belt course, flat tar-gravel roofs with curvilinear stucco parapets at N/S ends, central all-brick section with green clay-tile side-gable roof and two brick chimneys, knee-brace eaves, triple 1/1 windows N and NE, pivot windows, paneled doors E, freight double sliding doors S end of E elevation. Photos 1-2 viewed.

## Match decision

Chosen GERS `020f69cc-8b1b-4386-ae26-5e9d67b61fa7` v4, score 16.7, dist 23.3 m,
area 213.1 m², sources Microsoft ML Buildings. Nearest candidate 23.3 m, score 16.7, area 213.1 m2 vs nomination 28x90 ft=234 m2; elongated N-S plan and Front Ave address converge. Assumptive (<=25 m), identity_held. Next candidate 254 m away.
Anchor = footprint ring vertex-mean (-97.11679095, 33.93677635), never the NRHP point
(-97.11648695599996, 33.93674234400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9×21.52 m frame on footprint axes (u at -2.56°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/cupola
   as documented; lettering not modelled.

Heights eave 4.2 m / total 6.1 m from nomination form, story
count and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — love/07000913 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: footprint/model length short of nomination 90 ft (213 m2 vs 234 m2); central tile roof reads pyramidal in render rather than a clear side-gable
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Single-story elongated depot, flat end roofs with curvilinear-parapet suggestion, central green tile roof, two chimneys, knee brackets, triple/pivot window rhythm and freight door are all present. Brick lower/stucco upper split is approximated by brick texture plus trim bands rather than a true two-material wall. Regression/detail: openings regular, no invented signage lettering; chimneys and parapet arches correct in silhouette, curvilinear profile simplified.
