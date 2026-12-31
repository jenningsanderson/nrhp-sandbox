---
nrhp_ref: '85002047'
name: Baird, F. S., Machine Shop
state: arizona
county: maricopa
city: Phoenix
address: 623 E. Adams
gers_id: 3bc664a4-7aff-4e50-83c9-d8b12bbd5b26
overture_version: 1
status: finished
held_reason: null
lon: -112.0656536
lat: 33.44918736
eave_height_m: 4.2
total_height_m: 5.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002047
sculpt: sculpt.py
anchor:
  lon: -112.0656536
  lat: 33.44918736
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f7e6374c34045cc089844ab780b94040f7e6374c34045cc0b471c45a7cb9404081d07af832045cc0b471c45a7cb9404081d07af832045cc089844ab780b94040c2a563ce33045cc089844ab780b94040f7e6374c34045cc089844ab780b94040
  bbox:
  - -112.065692
  - 33.4491075
  - -112.065611
  - 33.4492406
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 85002047 — Baird, F. S., Machine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1929 F.S. Baird Machine Shop 1 story 25x50ft brick concrete foundation, pitched-truss built-up roof stepped parapet, segmental-arch double-hung wood windows, central double entry, 1-bay storefront two display windows filled. NPS Text not digitized; survey form+photos substitute cited. Front north Adams.

## Match decision

Chosen GERS `3bc664a4-7aff-4e50-83c9-d8b12bbd5b26` v1, score 112.5, dist 0.0 m,
area 110.7 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named Baird Machine Shop 112.5 point-in/111m2, 7.5x14.7m matches documented 25x50ft exactly.
Anchor = footprint ring vertex-mean (-112.06565360, 33.44918736), never the NRHP point [-112.06564741299997, 33.44914007800003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

Palette WALL [0.58, 0.34, 0.26, 1] ROOF [0.76, 0.72, 0.66, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 4.2 m / total 5.65 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85002047 Baird, F. S., Machine Shop

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: filled display windows modelled as dark glass and side segmental-arch window count is inferred
footprintProblem: none

## Critique
One-story brick machine shop at documented 25x50 ft scale, pitched built-up roof, stepped front parapet, central double entry flanked by display windows, arched side windows and cornice band match the supplemental photo well. Brick palette and pale roof are right; display-window fill and wood sash subdivision are simplified. Named point-in footprint matches dimensions exactly; Text not digitized, survey-form substitute.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Side arched windows regular; silhouette stepped parapet+gable correct; no chimney/dormers/signage expected.
