---
nrhp_ref: '92000957'
name: Naff House
state: arkansas
county: ashley
city: Portland
address: Jct. of 3rd Ave. and Fir St., NW corner
gers_id: 38812df1-2968-400d-9945-e771ff03811f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.50277069
lat: 33.23848957
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000957
sculpt: sculpt.py
anchor:
  lon: -91.50277069
  lat: 33.23848957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000661767672ce056c09d8026c2869e4040428303102de056c0afbd05c8869e40404888f2052de056c05ab33ade899e40404135142d2fe056c0b9e985f1899e40406bcbca402fe056c051ef4ee3839e404096b20c712ce056c04bbc4dc9839e4040661767672ce056c09d8026c2869e4040
  bbox:
  - -91.5028841
  - 33.2383968
  - -91.5027102
  - 33.2385847
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000957 — Naff House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

c.1919 Prairie School 2.5-story brick, irregular plan single-story front section + recessed porch south, intersecting slate gable roofs spreading eaves, two tall interior brick chimneys + exterior stone chimney east, concrete foundation. South shed porch between gabled sections, west porch gable open on four rectangular brick columns, tiled steps/deck, sidelight entry, large fixed + Prairie muntin windows, enclosed east porch section pair doors, two bays pair 4-pane casements + transoms, second-story gables grouping five fixed + transoms, tripartite centre, shed dormer horizontal window, varied side windows, banks five tall fixed bedroom gable. Photo viewed SE: dark brick, stone chimney, slate. Photos PDF placeholder; plates in Text viewed.

## Match decision

Chosen GERS `38812df1-2968-400d-9945-e771ff03811f` v4, score 32.1, dist 7.9 m,
area 287.6 m², sources Microsoft ML Buildings. score 32.1, dist 7.9m, area 287.6m2, margin 16.3; nearest <=25m at 3rd/Fir NW corner, 16.2x20.8m fits irregular house; assumptive identity_held=true.
Anchor = footprint ring vertex-mean (-91.50277069, 33.23848957), never the NRHP point [-91.50296711199996, 33.23848671300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 7.0 m / total 10.8 m from story count and photo proportion.
Palette WALL [0.52, 0.3, 0.24, 1] ROOF [0.24, 0.26, 0.3, 1] ACCENT [0.2, 0.26, 0.3, 1] texture brick, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 92000957 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Prairie School horizontal window banks — grouped five fixed lights, tripartite centre, Prairie muntins and shed-dormer horizontal window — are sparse single panels
footprintProblem: none

Irregular brick massing, intersecting slate gables, stone east chimney, porches and dark brick/slate palette follow nomination/photo, but intersecting roof geometry is messy and porch columns/steps/tiled deck are unclear. Identity assumptive; footprint fits irregular house. Regression/detail: openings too sparse for documented banks, chimneys present (interior pair weak), dormer silhouette unclear, no signage.
