---
nrhp_ref: '84001301'
name: Woodland
state: georgia
county: wheeler
city: Lumber City
address: GA 19
gers_id: 5d353ac9-ba88-4f9f-bed1-eacac4fb8cad
overture_version: 4
status: finished
held_reason: null
lon: -82.64119796
lat: 31.99704488
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001301.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001301.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001301
sculpt: sculpt.py
anchor:
  lon: -82.64119796
  lat: 31.99704488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d2623abe07a954c087269a513dff3f40c0536ddc07a954c0e56a1aca3fff3f40aeb7cd5408a954c08c0bac883fff3f40795c548b08a954c0604c440944ff3f403c7d4e8b0ba954c0021c316942ff3f40f443b63d0ba954c0234dbc033cff3f40245525db0aa954c058326c393cff3f40181d35cb0aa954c0cad9e0e93aff3f40f0a65b7608a954c05e375b2f3cff3f408b822a7f08a954c046dbe7e73cff3f40d2623abe07a954c087269a513dff3f40
  bbox:
  - -82.6413296
  - 31.9969927
  - -82.6410976
  - 31.9971319
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001301 — Woodland

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1877 two-story Victorian Eclectic country house, L-shaped main house + smaller two-story rear service building joined by two-story porch/walkway, weatherboard (scalloped paneling under front porch), multi-gabled roof two gable ends to front, large 6/6 sash bracketed cornices, brick foundation, five interior chimneys, five-bay front full-width porch central projecting portion, balustrade/posts carved brackets/arched sawnwork frieze repeated as bargeboard + central dormer, double paneled doors transom, French doors to porch, two bay windows south side. Photo 1 viewed. Rear service building/carriage house not modelled (matched footprint main house).

## Match decision

Chosen GERS `5d353ac9-ba88-4f9f-bed1-eacac4fb8cad` v4, score 90.0, dist 0.0 m,
area 234.8 m², sources Microsoft ML Buildings. score90 point-in-footprint margin75.1 area234.8m2; rear building candidate separate, flagged.
Anchor = footprint ring vertex-mean (-82.64119796, 31.99704488), never the NRHP point
(-82.64129144099996, 31.997067892000075). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 8°,
   u -11.3..9.1 m, v -4.6..8.8 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): five-bay front given shutters and bracketed cornices at every bay, French doors, glazed south bay windows (front+sides), central projecting porch portion with columns/balustrade, and a sawnwork frieze band with arch discs under the porch roof.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 7.0 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.88, 0.84, 0.74, 1], ROOF [0.3, 0.28, 0.26, 1],
ACCENT [0.25, 0.3, 0.28, 1], texture clapboard. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 84001301 Woodland

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photo 1 front viewed; photo 2 is caption page; rear service building/carriage house not modelled); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-84001301.png /
judge-render180-84001301.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 4/2/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: five-bay front facade openings do not read — upper sash windows with shutters/bracketed cornices, French doors and the two south bay windows are sparse/absent, and the porch lacks its central projecting portion, balustrade and arched sawnwork
footprintProblem: none

Massing/roof: L-shaped two-story house with multi-gabled roof, two front gable ends and five interior chimneys matches photo 1/Section 7 well. Openings/bays: too few windows on both rendered elevations for large 6/6 sash throughout; bay windows not legible. Features: full-width porch roof/posts, central dormer and chimneys present; sawnwork frieze/bargeboard, scalloped paneling and porch balustrade absent. Materials/color: cream weatherboard + dark roof palette right. Footprint fit: score 90 point-in-footprint for the main house; rear service building is a separate candidate, correctly flagged not modelled.
Regression/detail check: chimneys/dormer silhouette matches evidence (five chimneys, central dormer — no spire/statue); windows regular where present but under-counted, which is the regression to avoid fixing with irregular shapes.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: five-bay front is partly obscured by the porch roof and rear/side elevations remain sparse, with sawnwork discs slightly over-regular
footprintProblem: none

Stage-5 gives the five-bay front shutters + bracketed cornices at every bay, French doors, glazed south bay windows, central projecting porch portion with columns/balustrade and arched sawnwork frieze — matching photo 1's porch arches/balustrade and shuttered upper sash. Multi-gabled massing, two front gable ends, central dormer and five interior chimneys read well. Weatherboard palette correct (texture ignored in render). Regression vs stage-3: documented detail only, openings regular, no complexity without evidence; silhouette chimneys/dormer correct, no signage. Passes bar; sparse rear is the main residual.
