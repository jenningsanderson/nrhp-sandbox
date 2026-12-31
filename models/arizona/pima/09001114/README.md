---
nrhp_ref: 09001114
name: Villa Catalina
state: arizona
county: pima
city: Tucson
address: 3000-3034 E. 6th St. & 521-525 N. Country Club Rd.
gers_id: 6dc8f4b1-e072-4481-885d-7d60d7dddc26
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: complex resource; model is matched apartment
  building only'
lon: -110.92856282
lat: 32.23701439
eave_height_m: 6.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001114
sculpt: sculpt.py
anchor:
  lon: -110.92856282
  lat: 32.23701439
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000009e32ed516ebb5bc05c8d9191581e40401a7cabbf6fbb5bc0850c3f93581e404044fb58c16fbb5bc0f8d39002551e4040c769e3e36ebb5bc06314ba01551e404092c94ee46ebb5bc08d7ffa2a541e4040ed061be86bbb5bc0a5c1c826541e40408de7d8e66bbb5bc09ee4b3e1551e4040c3cc881c6cbb5bc09ee4b3e1551e4040c3cc881c6cbb5bc0b0abc953561e4040281fcc376cbb5bc0b0abc953561e40405dbf60376cbb5bc08688409a561e4040980288716dbb5bc0b007ee9b561e4040cea21c716dbb5bc0a36da1d0571e4040689258526ebb5bc0cdec4ed2571e40409e32ed516ebb5bc05c8d9191581e4040
  bbox:
  - -110.928696
  - 32.2369431
  - -110.9284608
  - 32.2370781
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: complex resource; model is matched
    apartment building only'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001114 — Villa Catalina

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Villa Catalina garden apartments (1957-61): two-story buff-brick apartment buildings, low-pitched hipped roofs with short ridgelines/deep projecting eaves, long cantilevered concrete balconies with open steel railings, wide banks of sliding glass doors, steel casement windows (XOX), exterior steel/concrete stairs, front terraces. Section 7 read; Photos PDF not digitized (1.9KB stub), text-only. Complex of 20 apartment buildings/24 contributing resources; matched footprint is one apartment building.

## Match decision

Chosen GERS `6dc8f4b1-e072-4481-885d-7d60d7dddc26` v2, score 38.9, dist 1.1 m,
area 240.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 38.9, dist 1.1m, area 240.0m2, bbox 22x15m; modelled one two-story apartment building within footprint. identity_held: complex resource, model represents the matched building only, not whole Villa Catalina complex.
Anchor = footprint ring vertex-mean (-110.92856282, 32.23701439), never the NRHP point
(-110.92859679999998, 32.23707906100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 20×13 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.78, 0.66, 0.5, 1], roof [0.62, 0.6, 0.56, 1], accent [0.3, 0.34, 0.36, 1], texture brick —
chosen to read as documented material, not generic tan. Heights eave 6.2 m /
total 7.6 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 4/3/3/3/3=3.20 HELD): long cantilevered balcony (slab, dense open rail, cantilever brackets) and ground terrace (slab plus planter/low walls with gaps) now on both long sides so the garden-apartment read survives any viewpoint -- front terraces unenclosed, rear low-walled per text; wide sliding-door banks aligned on both floors/sides opening onto balcony/terrace; exterior stair to the front balcony at the east end; XOX casements on both ends/floors. Accent darkened to dark glass. Regression vs stage 3: hipped deep-eave roof, buff brick and bay rhythm kept. Palette wall buff brick, roof pale shingle, accent dark glass, trim concrete balcony/terrace.

## Judge reviews

# Judge review — 09001114 Villa Catalina (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: model is one generic two-story apartment block with the long cantilevered balcony hidden on the far side and no front terraces, so it does not yet read as the documented garden-apartment building.
footprintProblem: complex

Critique: Text-only evidence. Low-pitched hipped roof with deep eaves, buff-brick palette, wide sliding-door banks, balcony slab/rail and exterior stair are present and massing proportions are good. Steel casement XOX pattern, open steel railing character and terraces are simplified. Footprint fits the matched building (dist 1.1 m) but the resource is a 20-building complex; model represents one building only, identity_held as complex, hence fit 3.

Regression/detail check: Bay rhythm is regular across both floors; detail check: stair is present but crude, no invented chimney/dormers, balcony rail is a plain rail run.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: roof is a heavy uniform grey hip and sliding-door/casement openings render as triangular shards, so buff-brick/XOX casement character is weak
footprintProblem: complex

Critique: Stage-5 fix verified (text-only evidence): long cantilevered balcony (slab, dense open rail, brackets) and ground terraces now on both long sides, sliding-door banks aligned both floors/sides, exterior stair to front balcony, XOX casements on ends. Garden-apartment read survives any viewpoint. Footprint fits the matched building but resource is a 20-building complex and model is one building only, footprint capped at 3.

Regression/detail check: Regression vs stage 3: hipped deep-eave roof, buff-brick palette and bay rhythm kept, hidden-balcony defect fixed; detail check: stair/balcony rail present but crude, no invented chimney/dormers.
