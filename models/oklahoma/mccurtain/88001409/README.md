---
nrhp_ref: '88001409'
name: Idabel Armory
state: oklahoma
county: mccurtain
city: Idabel
address: Washngton and SE Avenue F Sts.
gers_id: e33784c8-c4c5-4bfa-9819-dfe214569c46
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.82144301
lat: 33.8951992
eave_height_m: 5.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001409
sculpt: sculpt.py
anchor:
  lon: -94.82144301
  lat: 33.8951992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000542af23595b457c0a5f9635a9bf24040ae2d3c2f95b457c04c2a64f899f240408f0bbdb497b457c00b3bd6d699f24040a71f798c97b457c00f73936291f24040d21dc4ce94b457c00fa1a58691f24040f58079c894b457c081481a3790f24040a4c2d84290b457c0c86aa97290f240404bbf8e4990b457c0213aa9d491f2404064f6c3198db457c0c76471ff91f2404082829c418db457c0997ff44d9af2404010bee60b90b457c004920b299af24040811a081390b457c0bc97569e9bf24040542af23595b457c0a5f9635a9bf24040
  bbox:
  - -94.8217594
  - 33.8950261
  - -94.8211121
  - 33.8953741
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001409 — Idabel Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936 Idabel Armory single-story untooled native sandstone random rubble, essentially rectangular 86x124 ft with two 30x92 ft wings, central arched roof, lower flat-roof side sections, four garage doors, metal casement windows, parapets/pilasters/stepped corner stonework. Photos SE/front viewed.

## Match decision

Chosen GERS `e33784c8-c4c5-4bfa-9819-dfe214569c46` v4, score 90.0, dist 0.0 m,
area 1922.3 m², sources Microsoft ML Buildings. score90 point-in area1922m2 footprint 59x37.6 wider than nomination rectangle (wings); model footprint-rooted central+wing massing, footprint_problem complex/oversize flagged.
Anchor = footprint ring vertex-mean (-94.82144301, 33.8951992), never the NRHP point
(-94.82136676499994, 33.895356425000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 55×34 m block on footprint axes
   (u at 180°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): replaced gabled centre with segmented arched roof, four enlarged garage doors, stronger pilasters/parapet band, stepped corner stonework, darker sandstone; complex footprint remains flagged.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 5.2 m / total 8.0 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001409 Idabel Armory
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: central arched roof, four garage doors, parapets/pilasters and stepped corner stonework barely read; model is a flat-roof slab over a wider-than-nomination complex footprint (59x37.6m, 1922m2)
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Rectangular sandstone armory mass with wings is suggested and identity is point-in (score 90), but random-rubble stone renders flat pale, metal casements tiny, arched roof form lost. Complex/oversize footprint flagged by sculptor.
Regression/detail check: Openings regular where visible, no spurious dormers/chimney; arched-roof silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: central arched roof, four garage doors, parapets/pilasters and stepped corner stonework barely read; model is a flat-roof slab over a wider-than-nomination complex footprint (59x37.6m, 1922m2)
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (replaced gabled centre with segmented arched roof, four enlarged garage doors, stronger pilasters/parapet band, stepped corner stonework, darker sandstone; complex footprint remains flagged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
