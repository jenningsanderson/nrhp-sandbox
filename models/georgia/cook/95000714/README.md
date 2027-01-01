---
nrhp_ref: '95000714'
name: Cook County Courthouse
state: georgia
county: cook
city: Adel
address: 212 N. Hutchinson Ave.
gers_id: 3153652f-3b47-4199-8d64-81a5fcd47ae0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; exact-name candidate 103m from NRHP point; point offset
lon: -83.42375447
lat: 31.13921542
eave_height_m: 8.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000714
sculpt: sculpt.py
anchor:
  lon: -83.42375447
  lat: 31.13921542
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006700b90e1fdb54c0223e6656a5233f40960bf03820db54c05efd33deb1233f409b070b8222db54c0833bab60af233f4043df821120db54c096d4642195233f40b51666a11ddb54c08301dfc897233f40141c03571edb54c026b26a6b9f233f40e68931fa1bdb54c0f56915fda1233f40b0a1e58a1cdb54c003610212a8233f406700b90e1fdb54c0223e6656a5233f40
  bbox:
  - -83.4239812
  - 31.1389943
  - -83.4235826
  - 31.1394328
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; exact-name candidate 103m from NRHP point; point offset
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000714 — Cook County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1939 Stripped Classical courthouse: two-story white brick/finished limestone, flat gravel roof, originally symmetrical massive central block + identical side wings, 1973 south extension + east rear wing, central limestone curved triangular parapet, COOK COUNTY COURT HOUSE carved cornice (band only), fluted pilasters, decorative panels between floors, tall geometric aluminum windows, granite steps, globe lights. Photos 1-2 viewed.

## Match decision

REJECT nearest 1.3m/535.6m2 unnamed west block; chosen exact-name 'Cook County Courthouse' candidate 103.3m score25 area825.8 on Hutchinson Ave alignment (NRHP point offset). Identity by name/address convergence, identity_held. Chosen GERS `3153652f-3b47-4199-8d64-81a5fcd47ae0` v2, score 25.0,
dist 103.3 m, area 825.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-83.42375447, 31.13921542), never the NRHP point
(-83.42502972599993, 31.13915759200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-21, 21, -11, 11) (u0,u1,v0,v1) on footprint axes
   (u at -72.2°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): undifferentiated slab replaced by taller projecting central limestone block with identical lower side wings and a differentiated rear wing; curved triangular parapet and carved-cornice band on the central front, fluted pilasters, symmetrical tall windows, globe lights at the granite steps.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 8.2 m / total 9.9 m from nomination form and
photo proportion. Palette wall [0.86, 0.84, 0.8, 1] roof [0.45, 0.45, 0.44, 1] accent [0.25, 0.28, 0.32, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/cook/95000714

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 42x22 m undifferentiated slab loses the originally symmetrical massive central limestone block with identical side wings, curved triangular parapet and carved cornice; parapet appears as a side wedge
footprintProblem: wrong-shape

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photos 1-2 viewed. Two-story white-brick/limestone flat-roof mass in kind, but tall geometric aluminum windows are sparse on the long facade, fluted pilasters/decorative panels/granite steps/globe lights weak, 1973 south extension and east rear wing not differentiated. Exact-name candidate chosen at 103.3 m with NRHP point offset and identity_held; modelled rectangle overfills the 825.8 m2 outline shape. Regression/detail: window spacing irregular and central entry not centred on the principal facade; cornice lettering correctly band-only.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: central block and side wing are differentiated but capped by dark pitched roof slabs instead of the flat limestone massing; curved triangular parapet/carved cornice do not read and tall windows are sparse
footprintProblem: wrong-shape

Section 7 + photos 1-2: symmetrical central block/wings, pilasters, steps/globe lights improved in kind over the stage-3 slab, but principal facade rhythm, decorative panels and 1973/rear extensions remain weak. White-brick/limestone palette plausible in spec. Regression/detail: window spacing still irregular on wings; identity_held exact-name candidate at NRHP-point offset caps footprint fit.
