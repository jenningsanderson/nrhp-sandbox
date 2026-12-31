---
nrhp_ref: '91000583'
name: Glaser-Kelly House
state: arkansas
county: grant
city: Sheridan
address: 310 N. Oak St.
gers_id: 1113761c-f418-404f-9a3a-13d2f7d09708
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.40111144
lat: 34.30981094
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000583
sculpt: sculpt.py
anchor:
  lon: -92.40111144
  lat: 34.30981094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004fc4c7ccaa1957c05c165d28aa2741403600c056ae1957c08bc80b44aa274140c5baa761ae1957c099f8fe61a6274140319177b3ab1957c0a502dd4da62741400712cab1ab1957c057efcbf4a627414085da2560aa1957c05df4baeaa6274140fc3b365daa1957c0c8a4750aa82741406101a7d2aa1957c01ba3d00da82741404fc4c7ccaa1957c05c165d28aa274140
  bbox:
  - -92.4012684
  - 34.3097627
  - -92.4010232
  - 34.3098836
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000583 — Glaser-Kelly House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; photos viewed in Text PDF; Photos PDF placeholder/not digitized separately)

One-story Craftsman bungalow, irregular plan, main gable roof with hipped rear section, composition shingles, exposed rafters/flared eaves, cream novelty siding with maroon trim, continuous brick foundation, lone brick chimney, full-facade recessed west front porch with wooden balustrade and brick piers supporting square wooden columns, stucco half-timbered front gable with brackets, door with ten-pane transom/sidelights, paired four-over-one Craftsman windows, NE sleeping porch with casement pairs under low shed roof over fruit cellar, south carport on wooden columns/brick piers. Photos viewed in Text PDF (sleeping-porch interior; rear/side exterior p.31).

## Match decision

Chosen GERS `1113761c-f418-404f-9a3a-13d2f7d09708` v4, score 31.2, dist 8.8 m,
area 259.3 m², sources Microsoft ML Buildings. ASSUMPTIVE identity_held: score 31.2 (<34), nearest candidate dist 8.8m (<=25m) on Oak St matching 310 N. Oak St. address, area 259.3m2, margin 18.8; irregular footprint fits main block+rear hip+sleeping porch, but no point-in/address/name convergence in candidate data.
Anchor = footprint ring vertex-mean (-92.40111144, 34.30981094), never the NRHP point
(-92.40100559999996, 34.309951193000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0.0°), roof form per nomination.
2. Openings/features: bay rhythm, doors/windows/porch per Section 7/photos.
3. Refinement: columns/piers, chimneys, bands, steps as documented.

Heights eave 3.4 m / total 5.6 m from nomination/photo proportion.
Palette wall [0.93, 0.89, 0.78, 1], roof [0.36, 0.32, 0.3, 1], accent [0.45, 0.16, 0.18, 1], texture novelty siding.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 91000583 Glaser-Kelly House (arkansas/grant)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: full-facade recessed west porch with balustrade/brick piers and stucco half-timbered front gable do not read; maroon base ring floats
footprintProblem: none

Craftsman bungalow mass with main gable/hipped rear, cream siding/maroon trim, lone chimney, sleeping-porch and south carport masses are in kind and footprint is assumptive nearest on Oak St (identity_held). Front porch/gable identity features and paired 4/1 windows are token, so the house reads generic from the front.

Regression/detail: windows small/regular but sparse; brackets/chimney/carport present; floating base ring and weak porch are defects; no invented dormers.
