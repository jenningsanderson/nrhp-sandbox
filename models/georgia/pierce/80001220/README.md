---
nrhp_ref: '80001220'
name: Pierce County Courthouse
state: georgia
county: pierce
city: Blackshear
address: Main St.
gers_id: 71c59078-9695-42e0-b6fd-b7915e2e5b9e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.24298791
lat: 31.30662497
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001220
sculpt: sculpt.py
anchor:
  lon: -82.24298791
  lat: 31.30662497
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000f2006086908f54c080118f1f854e3f40e59425df918f54c0173f32c2804e3f40bd3b8d0f8e8f54c013995e07734e3f401d3059268d8f54c0532058fa754e3f400b218c448d8f54c0e7696567764e3f40b898fad48c8f54c0e6351bd0774e3f403bd6d6998c8f54c0649fb6fc764e3f4077ddb64a8b8f54c0df80e03b7b4e3f40c504357c8b8f54c02028b7ed7b4e3f40ad3830148b8f54c0d8ffef3e7d4e3f40d789cbf18a8f54c0cc3dc9c27c4e3f400dffe9068a8f54c0dc4026be7f4e3f40be58ce948c8f54c0c0acf5ea884e3f4023ab11b08c8f54c049d8b793884e3f405803ef3f8d8f54c09555229a8a4e3f40b7369e198e8f54c038b57dd9874e3f409adb734f8d8f54c092205c01854e3f40b1451cfc8e8f54c0a15687927f4e3f40f2006086908f54c080118f1f854e3f40
  bbox:
  - -82.2432783
  - 31.3064427
  - -82.2427995
  - 31.3068024
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 849eb630-3028-4036-9f0e-87c7120f58c4
  judge_agent: 8e7fc25d-0fe5-4061-ab78-e54f798aa0f0
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001220 — Pierce County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1902 Neoclassical two-story red-brick courthouse (shades of red, pink/white mortar), Corinthian distyle portico jutting forward with fluted metal columns, county name in gold in entablature, gold laurel wreath in pediment, colossal pilasters with stone trim alternating square+round-arched stone-trimmed windows, stone water table, rear brick addition, small rotunda. Photos PDF NOT digitized - text-only.

## Match decision

Chosen GERS `71c59078-9695-42e0-b6fd-b7915e2e5b9e` v2, score 115.0, dist 0.0 m,
area 798.7 m², margin 115.0 over next candidate, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Pierce County Courthouse'"],
candidate name Pierce County Courthouse. Anchor = footprint ring vertex-mean (-82.24298791, 31.30662497),
never the NRHP point [-82.24294791399996, 31.306515304000072].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.9×27.7 m frame (u at -46.3°, front +v, scaled to footprint area), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos as in sculpt.py.
3. Refinement: bands/porch/tower/chimneys/brackets as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): windows now alternate square and round-arched between pilasters on front and sides per text, wreath disc moved into pediment face, rear addition inside outline extents. Regression-checked vs stage-3; no added complexity without evidence.

Heights eave 7.8 m / total 10.4 m. Gaps/inference: Text-only; roof inferred hip; distyle=two portico columns as written; gold lettering/wreath as disc only.
Mapillary not used — NPS text/photos (or text-only where noted) were the evidence.

## Judge reviews

# Judge review - 80001220 Pierce County Courthouse (pierce County, Georgia)

Separate independent judge (j-ga6), not the sculptor. Local only; sculpt.py not edited.
Evidence: Thematic nomination description viewed; Photos PDF not digitized - text-only; render viewed.
Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: All windows are round-arched on both floors, contradicting the alternating square and round-arched stone-trimmed windows in the text.
footprintProblem: wrong-shape

## Critique

Massing/roof: two-story block with rear addition and jutting portico; hipped roof is inferred (text silent) and the small rotunda is interior, correctly not an exterior feature. Openings/bays: regular bays but every front/side window is arched, where the text specifies colossal pilasters alternating with square and round-arched windows - the alternation, a key rhythm, is lost. Features: distyle portico with two columns is correct as written, with pediment, pilaster strips and stone water table; Corinthian capitals, fluting, gold county name in the entablature and gold laurel wreath are reduced to a disc floating at the facade plane above the eave line. Materials/color: red brick with stone trim correct; pink/white mortar and gold accents absent. Footprint fit: named, point-in, 799 m2, but an 18-vertex outline is modelled as a full area-scaled rectangle plus rear addition and portico, double-counting the addition.

## Regression / detail check

Regression/detail: stages present, candidate = stage-3. Windows are regular but uniformly arched - a detail regression against the text. Fix first: alternate square/arched windows between pilasters, move the wreath disc into the pediment, rebuild massing from outline extents.

## Re-judge (rj-ga6, independent, stage-5)

Separate re-judge agent, not sculptor/fixer. Evidence: nomination Section 7 text + photos from cache-ga6 (text-only where Photos not digitized); candidate.gltf rendered via pipeline/render_gltf_png.py and verified identical to rounds/stage-5.gltf (md5), compared vs stage-3 render. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: 18-vertex outline still modelled as area-scaled rectangle plus rear addition; hipped roof inferred (text silent) and gold county name/wreath reduced to a disc.
footprintProblem: wrong-shape

Critique: Windows now alternate square and round-arched between pilasters on front and sides per text, wreath disc moved into pediment face, rear addition inside outline extents. Distyle (two-column) Corinthian portico, stone water table and red-brick/stone palette correct; pink/white mortar, fluting/capitals and gold lettering absent. Interior rotunda correctly not exterior.

Regression/detail check: Regression vs stage-3: all-arched windows and floating wreath disc fixed, no unsupported complexity. Alternating window regularity is the key rhythm and now reads; pediment/portico silhouette plausible text-only.
