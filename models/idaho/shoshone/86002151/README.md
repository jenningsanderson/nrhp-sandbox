---
nrhp_ref: '86002151'
name: Red Ives Ranger Station
state: idaho
county: shoshone
city: Avery
address: SE of Avery on Forest Service Rd. 218
gers_id: 4bf575b7-bff9-455a-b1f2-b0d521d1b54b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.352607725
lat: 47.0569182
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002151
sculpt: sculpt.py
anchor:
  lon: -115.352607725
  lat: 47.0569182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0da899290d65cc04ef5bfb744874740f99859958ed65cc006291d5146874740cd0d3cad91d65cc0c7962f794d8747407fafd7aa93d65cc00f63d2df4b874740e0da899290d65cc04ef5bfb744874740
  bbox:
  - -115.3527629
  - 47.0567846
  - -115.3524526
  - 47.0570518
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002151 — Red Ives Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium-high (polygon overlap + documented dims; complex).

## Evidence (Section 7 read; Photos PDF viewed)

Red Ives Ranger Station: five CCC buildings 1935-39, rustic frame, oil-soaked cedar shake siding brown with white trim. Matched footprint dimensions 28.1x10.7 m match Garage/Warehouse/Shop (1936, 30x89-2 ft = 9.1x27.2 m, metal hip roof, set into hillside, rear roof dormer, seven vehicle bays of which five blocked with framing/windows ca.1960). Photos: barn, garage/warehouse/shop side/front looking east, administrative building. Other four buildings (admin 30x60, ranger house 32x55, barn 18x30, power house 12x12 ft) are NOT modeled; complex flagged.

## Match decision

Chosen 4bf575b7 v2 (score 44.9, polygon-overlap 1.00, name 'Red Ives Cabin') — name is generic but footprint size/form uniquely matches the documented garage/warehouse/shop among the five; modeled as that building only. Rejected da62eaa9/73ede031/a53af2cb polygon-overlap blocks (other complex buildings, smaller).
Anchor = footprint ring vertex-mean (-115.352607725, 47.0569182), never the NRHP point
(-115.35258846889201, 47.055448580462595).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.1x9.6 m model on footprint axes (u at -59°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.4 m / total 5.6 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.3, 0.2, 0.13, 1], roof [0.45, 0.42, 0.4, 1], accent [0.9, 0.88, 0.82, 1], texture wood.
Gaps: Which long side carries bays taken from photo (southwest side); rear dormer position approximate. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Complex cap honest: only Garage/Warehouse/Shop of five CCC buildings modelled. Seven bays now legible (five blocked/framed shop bays + two vehicle doors), invented front brackets and side window removed, rear windows reduced to sparse pair, rear dormer seated into hip slope, white corner boards/eave trim and hillside foundation added. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 86002151

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Complex: only the Garage/Warehouse/Shop is modelled of five eligible CCC buildings, so the nomination as a whole is not represented.
footprintProblem: complex

For that one building, 28.1x9.6m hip-roofed brown shake mass, five blocked bays plus two vehicle doors, rear dormer and white trim match documented 30x89ft dims; rear/side windows and front brackets are partly invented.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Complex: only the Garage/Warehouse/Shop is modelled of five eligible CCC buildings, so the nomination as a whole is not represented and footprint fit is capped.
footprintProblem: one-of-several

Regression check vs stage-3 (3.40): flat, no regression. Seven bays (five blocked/framed, two vehicle doors), rear dormer seated in the hip slope, white trim and hillside foundation match the 30x89ft building; rear windows remain partly invented.
