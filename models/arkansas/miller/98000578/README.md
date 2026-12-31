---
nrhp_ref: '98000578'
name: Miller County Courthouse
state: arkansas
county: miller
city: Texarkana
address: 400 Laurel St.
gers_id: 6738d634-ada8-4239-aafc-3c8b74c91cfa
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.0384332
lat: 33.42645268
eave_height_m: 13.2
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000578
sculpt: sculpt.py
anchor:
  lon: -94.0384332
  lat: 33.42645268
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000c88965e9798257c0a52daef199b64040cdfee5ff7a8257c0ffee78ee98b6404092d2c7d7798257c078e9cb7795b64040e06f0f9d798257c0428e52ae95b6404063546353788257c08c7ad2d391b6404075d65d8f788257c098569e9b91b64040b10b5064778257c0ab15b71b8eb64040887bd1c3758257c045d4449f8fb640405e2a36e6758257c0c8e0720690b64040248bea63748257c09e2d7b6d91b64040b38d89de738257c0a9efa1e991b64040065ed2bd738257c0a4607c8791b64040192ebcdc718257c0afc0464893b640409cdec5fb718257c037d263a593b6404019a48570718257c055d1692794b6404090300c58728257c06578a2da96b640401340d6f8718257c006cc8d3397b64040b922e7b3728257c03abf72ce99b640400630c099738257c0399f950f9cb640404df38e53748257c07575c7629bb64040be7a2645758257c04a8e85329eb64040d55a9885768257c05023e3079db640409a87026c768257c0fdc863bc9cb64040da9832cb798257c0db5a159799b64040c88965e9798257c0a52daef199b64040
  bbox:
  - -94.0387573
  - 33.4262118
  - -94.0381738
  - 33.4267028
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 1.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000578 — Miller County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1939 four-story WPA Moderne/Art Deco cut-limestone + molded-concrete courthouse, symmetrical plan, central block 11 bays front (SW, Laurel St) with central entry, flanking one-story wings 4 bays, side NW elevation 8-bay central + 3-bay wings, set-back fourth-floor jail, flat built-up roof, stepped pilasters with eagles + MILLER COUNTY COURTHOUSE inscription, 12 stone steps with balustrades/lamps, 1974 east addition matching stone. Section 7 read; entrance photo viewed.

## Match decision

Chosen GERS `6738d634-ada8-4239-aafc-3c8b74c91cfa` v4, score 25.2, dist 14.8 m,
area 1594.0 m², sources OpenStreetMap, Microsoft ML Buildings.
NRHP point offset ~1km east (candidates there are 76-117m2 houses, rejected); chosen footprint named 'Miller County Courthouse' 6738d634 area 1594m2 height 14.2m at 400 Laurel (from Adams 08000726 candidate list, dist 14.8m from that point) - exact name/address convergence. Identity high by name, point offset flagged; same footprint rejected for Adams station.
Anchor = footprint ring vertex-mean (-94.03843320, 33.42645268), never the NRHP point
(-94.02742349399995, 33.42654001000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.5×42.8 m extents on footprint axes
   (u at 120°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.2 m / total 15.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 98000578 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/1/2/3/3 = 2.20
Verdict: HELD
Largest discrepancy: window grids float detached on both sides of the block; 11-bay front, wings, eagles/inscription and entry steps do not read
footprintProblem: none

Identity: high by exact name Miller County Courthouse at 400 Laurel despite NRHP point ~1km offset.
Critique: Limestone color and set-back upper floor present, but openings placement is broken and Moderne pilaster rhythm absent.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
