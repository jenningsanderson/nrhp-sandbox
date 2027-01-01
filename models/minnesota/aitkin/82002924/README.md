---
nrhp_ref: '82002924'
name: Aitkin Carnegie Library
state: minnesota
county: aitkin
city: Aitkin
address: 121 2nd St., NW
gers_id: 8f7b96fb-4bfb-4d45-b493-c30f24103c0b
overture_version: 2
status: finished
held_reason: null
lon: -93.7093673
lat: 46.53318222
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002924
sculpt: sculpt.py
anchor:
  lon: -93.7093673
  lat: 46.53318222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f06316eb656d57c0148d5a064144474090f98040676d57c0c18eff024144474030da3e3f676d57c0fd080d0e40444740301cbe3b686d57c03eca880b40444740e83e4a36686d57c07c7e18213c444740c1ff56b2636d57c00b39002c3c44474009ddcab7636d57c06849360d404447409044d4e9656d57c0ebcb2d0840444740f06316eb656d57c0148d5a0641444740
  bbox:
  - -93.7094869
  - 46.533085
  - -93.70921
  - 46.5332344
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002924 — Aitkin Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1911 Carnegie library, buff brick one-storey rectangle, elevated basement/stone watertable, concrete foundation, low-pitched hipped red-tile roof with ornamental hip knobs, symmetrical central classical pedimented portico/recessed entry flanked by two sets of three double-hung windows, similar triple windows sides, single rear window. Photo viewed.

## Match decision

chosen candidate idx0 score 90.0 dist 0.0m area 299.7m2 margin_vs_other 64.7 sources OpenStreetMap,Microsoft ML Buildings name=Jaques Art Center; footprint 21.2x16.5m at 0deg. Anchor = footprint ring vertex-mean (-93.70936730, 46.53318222), never the NRHP point [-93.70936191399994, 46.53317188400007].
Identity: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.2×16.5 m on footprint axes (u at 0°, centre offset 1.44,-2.49), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 5.2 m / total 7.4 m from nomination form and photo proportion.
Palette wall [0.78, 0.66, 0.48, 1] roof [0.55, 0.22, 0.16, 1] accent [0.85, 0.82, 0.72, 1] texture brick.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002924 (mn17j, independent judge, not sculptor)

Scores: 4/4/3.5/4/3.5 = 3.80
Verdict: PASS
Largest discrepancy: central portico is a pyramid cap on columns, not a classical pedimented portico with recessed entry
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Buff-brick one-storey rectangle on elevated basement/stone watertable, low hipped red-tile roof with hip knobs, symmetrical triple double-hung windows flanking the central door, triple side windows, single rear window and basement windows all match nomination and photo; named footprint (Jaques Art Center, score 90). Solid rectangle slightly overfills the 299.7m2 polygon. Cornice/band simplified; entry steps present.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
