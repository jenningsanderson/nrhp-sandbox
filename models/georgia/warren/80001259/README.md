---
nrhp_ref: '80001259'
name: Warren County Courthouse
state: georgia
county: warren
city: Warrenton
address: Courthouse Sq.
gers_id: c32a0d95-8601-426f-bb34-8df8d9b522a5
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.66228202
lat: 33.40664648
eave_height_m: 8.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001259
sculpt: sculpt.py
anchor:
  lon: -82.66228202
  lat: 33.40664648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000065f558445eaa54c06ec0e78711b440401e108d9367aa54c045b7031a11b4404078fccd7a67aa54c09524743c0bb44040449957bf63aa54c065cee9680bb440407a39ecbe63aa54c006989e550bb440403f106ad061aa54c0b9cc446c0bb4404033ef82d261aa54c035d483dd0bb44040e860472d5eaa54c0dcfe4b080cb4404065f558445eaa54c06ec0e78711b44040
  bbox:
  - -82.6625718
  - 33.4065929
  - -82.6619981
  - 33.406785
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001259 — Warren County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Neo-Classical cross-plan brick/concrete courthouse, amphi-prostyle tetrastyle in-antis facade, projecting corner pavilions, crisp white detailing on red brick, four double-door entrances, rectangular flat-arch windows both stories, interior chimneys, hipped roof with shallow octagonal dome and knobbed cupola. Photos PDF not digitized; text-only. South central portico protrusion is in footprint.

## Match decision

Chosen GERS `c32a0d95-8601-426f-bb34-8df8d9b522a5` v3, score 90.0, dist 0.0 m,
area 1022.6 m², sources OpenStreetMap, Microsoft ML Buildings, margin 73.3.
score 90.0 point-in-footprint, dist 0, area 1022.6 m2, margin 73.3; 53.3x21.2 m outline with south portico notch.
Anchor = footprint ring vertex-mean (-82.66228202, 33.40664648), never the NRHP point
(-82.66236071499998, 33.40676866600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 8.5 m / total 15.0 m. Eave 8.5m/hip 11m/dome-cupola 15m from two-story form; Overture height 4.61m rejected as under-read.
Palette WALL [0.6, 0.33, 0.26, 1] / ROOF [0.32, 0.33, 0.35, 1] / ACCENT [0.92, 0.9, 0.85, 1],
texture brick, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 80001259 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: cross plan and shallow octagonal dome/knobbed cupola are not legible: the model is a 53 m long hip-roofed slab with a small flattened dome disc, against the text-only Neo-Classical description
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Two-story red-brick mass with white detailing, corner pavilions, south tetrastyle portico in the footprint notch, four double-door entrances, rectangular flat-arch windows both stories, interior chimneys and hipped roof are present in kind; identity secure (score 90, point-in, 1022.6 m2). But amphi-prostyle in-antis form is only suggested (north columns inferred), corner pavilions are shallow strips on a slab rather than a cross plan, and the dome drum/cone/cupola stack is under-scaled and sunk into the hip roof so the identity silhouette is lost. Red brick/white trim palette is correct.
Regression/detail check: window rhythm regular both stories, dome is a dome/cupola not a spire/statue but too small to read, chimneys present, no signage invented. Stage-3 portico/dome additions are evidence-based; they need scale/legibility, not new ornament.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: shallow octagonal dome/knobbed cupola still sits sunk into the hip roof and reads as a small disc/finial rather than the identity silhouette, on a 53 m slab whose pavilion/portico extensions overhang the footprint depth
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

TEXT-ONLY (Photos PDF not digitized). Stage-5: corner pavilions project clear of the slab, north arm + tetrastyle added for amphi-prostyle in-antis, pedimented porticos both ends, larger octagonal dome drum/cone/cupola stack, four double-door entrances, rectangular flat-arch windows both stories, interior chimneys, red brick/white detailing. Identity secure (score 90, point-in) but modelled depth with porticos exceeds the 21.2 m footprint depth, capping footprint fit at 3; cross plan is suggested rather than legible in render.

Regression/detail check: Regression vs stage-3: pavilion/portico/dome scaling is text-based, window rhythm regular, dome/cupola is not a spire/statue, chimneys present, no signage invented; added north portico is documented amphi-prostyle, not undocumented complexity.
