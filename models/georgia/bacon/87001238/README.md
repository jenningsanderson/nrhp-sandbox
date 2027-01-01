---
nrhp_ref: '87001238'
name: Rabinowitz Building
state: georgia
county: bacon
city: Alma
address: 203--205 W. Eleventh St.
gers_id: e4d7a5de-e49c-4172-ad6a-89bccebd4ab2
overture_version: 2
status: finished
held_reason: null
lon: -82.46692767
lat: 31.54309633
eave_height_m: 7.8
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001238.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001238.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001238
sculpt: sculpt.py
anchor:
  lon: -82.46692767
  lat: 31.54309633
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d356db03e39d54c06f224443108b3f406e1805c1e39d54c0ed461ff3018b3f40bcd52945e19d54c0fa844776008b3f40ec736b88e09d54c052e1bec40e8b3f40d356db03e39d54c06f224443108b3f40
  bbox:
  - -82.467026
  - 31.5429758
  - -82.4668294
  - 31.5432169
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 87001238 — Rabinowitz Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1915 two-story brick commercial building, flat roof, multi-colored glazed green/white brick front facade, recreated first-floor store entrances display windows recessed doorways transoms (two stores), paired sash windows second-floor front (photo 1: three bays, paired windows, checker/diamond glazed pattern, striped pilasters, pressed-metal cornice), numerous regular windows other sides, rear two garage-like doors + windows both floors. Lot 60x80ft.

## Match decision

Chosen GERS `e4d7a5de-e49c-4172-ad6a-89bccebd4ab2` v2, score 60.8, dist 4.2 m,
area 357.8 m², sources OpenStreetMap, Microsoft ML Buildings. score60.8 dist4.2m name-sim1.00 'Rabinowitz Building' margin39.7 area357.8m2 14.6x24.6m plan.
Anchor = footprint ring vertex-mean (-82.46692767, 31.54309633), never the NRHP point
(-82.46686509199998, 31.542938407000065). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -12°,
   u -7.7..7.7 m, v -12.5..12.5 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): front facade given green/white checker glazed-brick bands (spandrel+frieze), stepped diamond pattern, striped pilasters, stacked pressed-metal cornice with dentils, and legible storefronts (display windows/recessed doors/transoms); flat roof inset so it no longer reads as a pitched cap; side windows densified regularly.
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 7.8 m / total 8.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.84, 0.86, 0.78, 1], ROOF [0.3, 0.3, 0.3, 1],
ACCENT [0.14, 0.32, 0.26, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 87001238 Rabinowitz Building

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photo 1 front facade viewed; photo 2 is caption page); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-87001238.png /
judge-render180-87001238.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/2/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: the multi-colored glazed green/white checker-brick front facade with striped pilasters, diamond pattern and pressed-metal cornice (photo 1, the building's notable feature) is simplified to a few green accent blocks/bands on a plain cream wall
footprintProblem: none

Massing/roof: two-story flat-roofed commercial block and 14.6x24.6 m plan are right, but roof slab overhang reads as a pitched cap. Openings/bays: three-bay paired second-floor sash windows and two recreated storefronts (display windows, recessed doorways, transoms) do not read as such; side/rear numerous regular windows and rear garage-like doors are sparse. Features: cornice, striped pilasters and checker/diamond glazed pattern absent in effect. Materials/color: cream wall + green accent palette hints at the glazed brick but does not deliver the green/white pattern that is the facade. Footprint fit: score 60.8, name-sim 1.00, plan matches the 60x80 ft lot building.
Regression/detail check: side windows irregularly sparse against 'numerous, regularly spaced'; silhouette — flat roof + pressed-metal cornice must cap the front, no signage lettering documented to invent.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: side/rear elevations are plain cream with oversized green windows, so the green/white checker identity is concentrated on the foreshortened front; rear garage-like doors are token
footprintProblem: none

Stage-5 gives the front green/white checker glazed-brick spandrel/frieze bands, stepped diamond pattern, striped pilasters, stacked pressed-metal cornice with dentils and legible storefronts (display windows/recessed doors/transoms), insets the flat roof so it no longer reads as a pitched cap, and densifies side windows regularly — fixing stage-3's few green blocks on cream. Three-bay paired-sash front matches photo 1 in structure. Regression vs stage-3: documented pattern only, regular rhythm, no signage lettering modelled. Passes bar; side-wall plainness is the residual.
