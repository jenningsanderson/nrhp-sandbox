---
nrhp_ref: '100001229'
name: Hilgeman, Franklin, House
state: arizona
county: maricopa
city: Phoenix
address: 333 W. Loma Ln.
gers_id: 6314e650-27c2-4e21-86e7-d0fc24627c94
overture_version: 1
status: finished
held_reason: null
lon: -112.08008059
lat: 33.55350194
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001229
sculpt: sculpt.py
anchor:
  lon: -112.08008059
  lat: 33.55350194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000d9791b9b1d055cc06e15c440d7c640402140868e1d055cc083a10e2bdcc64040200c3cf71e055cc0541d7233dcc6404008ca6dfb1e055cc01a53b0c6d9c640407ee02a4f20055cc0eace13cfd9c640409622f94a20055cc025cd1fd3dac640401310937021055cc0f54883dbdac640401310937021055cc02bbea1f0d9c640404837c2a222055cc0fc3905f9d9c640404837c2a222055cc03e5dddb1d8c640407218cc5f21055cc06de179a9d8c640407218cc5f21055cc06e15c440d7c64040ae64c74620055cc06e15c440d7c64040ae64c74620055cc0081c0934d8c64040384e0af31e055cc038a0a52bd8c64040200c3cf71e055cc03f912749d7c64040d9791b9b1d055cc06e15c440d7c64040
  bbox:
  - -112.080239
  - 33.553444
  - -112.079929
  - 33.553595
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001229 — Hilgeman, Franklin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed where digitized)

1921-25 vernacular malapai rock house with quartz highlighting windows, west wing living/kitchen over basement, east wing bedrooms, center room originally open with three large arched south openings + north truss (later enclosed windows/French doors), quartz chimney west wall, cedar shake/shingle roofs, porte cochere trusses, 2200sqft. Text+figures read; shed not modelled.

## Match decision

Chosen GERS `6314e650-27c2-4e21-86e7-d0fc24627c94` v1, score 90.0, dist 0.0 m,
area 277.1 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate 77.6.
score90 point-in area277.1m2 bbox28.8x16.7 fits house+porte cochere; margin 77.6.
Anchor = footprint ring vertex-mean (-112.08008059, 33.55350194), never the NRHP point
(-112.08012999999994, 33.55353800000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.

Palette wall [0.42, 0.36, 0.32] / roof [0.48, 0.38, 0.28] / dark glass [0.08, 0.11, 0.15],
texture stone. Heights eave 3.4 m / total 6.0 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 100001229 Hilgeman, Franklin, House (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read with figures; Photos PDF placeholder, text/figures-only judgement. Identity confident: point-in footprint.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 4.0/3.5/3.5/3.5/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Quartz highlighting around windows is absent, and the porte-cochere is a simplified gabled canopy on two columns rather than the documented truss structure
footprintProblem: none

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

West/centre/east wing massing with intersecting gables, three large arched south openings in the centre room, quartz chimney on the west wall, regular casements and extent matching the point-in footprint all fit the malapai rock house description. Dark stone palette/TEXTURE (renderer-ignored) and cedar shake/shingle brown roof are correct; accent is dark glass only.

## Regression + detail check

Regression/detail: arches, chimney and porte-cochere are evidenced defining features; openings regular/on-plane, canopy attached and roofed, no bowtie/floating openings. Shed is absent as documented in README. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.
