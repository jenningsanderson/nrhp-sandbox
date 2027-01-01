---
nrhp_ref: '84001648'
name: Davis, E. C., House
state: minnesota
county: polk
city: Crookston
address: 406 Grant St.
gers_id: cbd5a078-6dd3-436e-9d23-4ad25f9c874f
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 15.5m'
lon: -96.60540121
lat: 47.7828361
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001648
sculpt: sculpt.py
anchor:
  lon: -96.60540121
  lat: 47.7828361
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000ec754133be2658c08495af7037e4474021109ebfbf2658c05b16026f37e447408c50c7bebf2658c0af1a95e535e44740200d0286c02658c01a5bbee435e447402c2ee983c02658c0fe39162532e44740cdb2823ac02658c0fe39162532e4474038f3ab39c02658c005453d8e30e447400aeb1049be2658c02fc4ea8f30e44740690a534abe2658c09fbb13a232e44740a53ca9e5bd2658c0337beaa232e44740a53ca9e5bd2658c0e667d94933e447406adfdc5fbd2658c07b27b04a33e44740c9fe1e61bd2658c02060adda35e4474057b66a32be2658c08ba0d6d935e44740ec754133be2658c08495af7037e44740
  bbox:
  - -96.6055007
  - 47.7827318
  - -96.6053085
  - 47.7829419
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 15.5m'
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001648 — Davis, E. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1879-80 Italianate house, yellow brick made on site, nearly square two-story main section with 1.5-story rectangular rear wing, two-story semi-octagonal bay off east side, double-sash windows between decorative wood panels / segmental-arched openings, brick sills and hood molds, low hipped main roof, gabled rear wing, wide eaves on large paired scroll brackets, exaggerated round arch at front roofline enclosing porthole window, second porthole on east rear wing, two chimneys, front single panelled door left of two windows under frame porch extending width of front facade. Photo 1 viewed.

## Match decision

Chosen GERS `cbd5a078-6dd3-436e-9d23-4ad25f9c874f` v2, score 24.5, dist 15.5 m,
area 255.2 m², sources OpenStreetMap, Microsoft ML Buildings.
score 24.5, dist 15.5m, area 255.2m2, margin 9.7; nearest <=25m assumptive (identity_held, road match unverified). Footprint main+rear wing+east bay protrusion matches nomination plan.
Anchor = footprint ring vertex-mean (-96.60540121, 47.78283610), never the NRHP point
(-96.60529020999996, 47.782601828000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 0.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 9.4 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — polk 84001648 Davis, E. C., House

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 3/2/2/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: two-story semi-octagonal east bay is modelled as a rectangular block and the full-width front porch/porthole arch are barely readable
footprintProblem: unsure-match

Critique: Massing/roof: nearly square two-story main section, lower rear wing and low hip/gable roofs read in outline. Openings/bays: windows are sparse and arched/triangular where nomination describes rectangular double-sash windows between wood panels with segmental arches. Features: porch columns are marginal, paired scroll brackets, hood molds, decorative panels and exaggerated front porthole arch are missing; a stray cylindrical form at the roof edge is unexplained. Materials/color: yellow brick rendered pale beige-yellow is the closest palette element, trim undifferentiated. Footprint: main+wing+bay plan matches, but match is assumptive nearest at 15.5 m with road match unverified, so identity remains held.
Regression/detail: window regularity poor and openings distort; silhouette detail check fails on porthole/brackets; chimneys present in script but only one reads; no signage/dormers documented.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
