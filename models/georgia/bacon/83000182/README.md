---
nrhp_ref: '83000182'
name: Alma Depot
state: georgia
county: bacon
city: Alma
address: Dixon and 11th Sts.
gers_id: 88430f2e-f255-4cc0-85f6-771804c2a9c4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.46906405
lat: 31.54297875
eave_height_m: 3.7
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000182
sculpt: sculpt.py
anchor:
  lon: -82.46906405
  lat: 31.54297875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001469d1f1079e54c04209336dff8a3f40ff52509b029e54c05b858373fc8a3f4046d49f58029e54c04c4f58e2018b3f405bea20af079e54c033d307dc048b3f401469d1f1079e54c04209336dff8a3f40
  bbox:
  - -82.4692349
  - 31.5429146
  - -82.4688932
  - 31.5430429
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000182 — Alma Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1906 one-story rectangular frame depot, flush novelty siding, low roof broad overhanging eaves little ornament, east roof end hipped/west gable, composition shingles (orig tile), paneled doors, plain window surrounds, some iron burglar bars, angled corner braces, exposed rafters three sides, waiting rooms east/office middle with south observation bay diamond sash/warehouse west ~60x27ft sliding doors each side+end, platform remains south/west. Photo 1 viewed.

## Match decision

Chosen GERS `88430f2e-f255-4cc0-85f6-771804c2a9c4` v2, score 59.2, dist 5.8 m,
area 290.8 m², sources OpenStreetMap, Microsoft ML Buildings. score59.2 dist5.8m name-sim1.00 'Alma Depot' margin27.3 area290.8m2 31.3x9.3m long rectangle matches.
Anchor = footprint ring vertex-mean (-82.46906405, 31.54297875), never the NRHP point
(-82.46928882799995, 31.543000719000077). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -9°,
   u -15.7..15.7 m, v -4.7..4.7 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): warehouse sliding doors enlarged on both sides (west end, corrected north-side placement) and end, with tracks/frames; observation bay enlarged with diamond sash and side windows; south/west platform extended, brace posts and denser rafter tails added; undocumented chimney removed.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 3.7 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.62, 0.55, 0.44, 1], ROOF [0.32, 0.3, 0.28, 1],
ACCENT [0.2, 0.22, 0.24, 1], texture clapboard. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 83000182 Alma Depot

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photo 1 front/side viewed; photo 2 is caption page); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-83000182.png /
judge-render180-83000182.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 4/2/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: warehouse sliding doors (two per side plus end), south observation bay with diamond sash, and platform/braces/rafters are not legible — long elevations are near-blank with a few small windows
footprintProblem: none

Massing/roof: one-story long rectangular frame depot with low broad-overhanging roof matches photo 1/Section 7; east-hipped/west-gable roof ends are ambiguous in renders. Openings/bays: paneled doors/plain windows under-counted; large sliding warehouse doors missing as openings. Features: overhang present, but angled corner braces, exposed rafters, observation bay and loading platform absent/token; a stray chimney-like element is not in the evidence. Materials/color: flush novelty siding as clapboard texture with tan-brown palette and dark composition-shingle roof plausible (original tile noted). Footprint fit: score 59.2, name-sim 1.00 'Alma Depot', 31.3x9.3 m long rectangle matches.
Regression/detail check: no irregular openings, but identity features are missing rather than over-complicated; silhouette — low roofline correct, no dormers/signage documented, remove/justify any chimney.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: low broad roof is a set of overlapping dark planes that swallows the eaves/rafter/brace detail, and the south observation bay with diamond sash is not clearly legible
footprintProblem: none

Stage-5 enlarges warehouse sliding doors both sides (west end, corrected north placement) and end with tracks/frames, enlarges observation bay with diamond sash/side windows, extends south/west platform, adds brace posts/denser rafter tails and removes the undocumented chimney — addressing stage-3's near-blank long elevations. Long 31.3x9.3 m massing and platform read, but roof-plane overlap and dark door slabs dominate; waiting-room/office windows sparse. Novelty-siding/composition-shingle palette plausible (texture ignored). Regression: chimney removal is a correction, no undocumented complexity; no signage modelled.
