---
nrhp_ref: '82001027'
name: Peterson and Mustard's Hermitage Farm
state: delaware
county: kent
city: Smyrna
address: E of Smyrna off DE 325
gers_id: b11b41fd-9eac-4358-88a7-a3594aa8f51f
overture_version: 2
status: finished
lon: -75.56948074285715
lat: 39.29129471428571
eave_height_m: 6.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001027
anchor:
  lon: -75.56948074285715
  lat: 39.29129471428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e3fdb8fd72e452c0d5cc5a0a48a543407e213f7672e452c05927785446a54340979af34270e452c0e1d638f647a543408a8adde371e452c002f797384da54340e3b5018e73e452c0d3d457fc4ba543401f02fd7472e452c02e5adb6f48a54340e3fdb8fd72e452c0d5cc5a0a48a54340
  bbox:
  - -75.5695529
  - 39.2912088
  - -75.5693519
  - 39.2914191
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8cef21f3-8062-4999-8e89-2f3534248f0f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001027 — Peterson and Mustard's Hermitage Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Peterson and Mustard's Hermitage Farm (Road 325, Smyrna vicinity). Evidence: NPS Text Sec.7 + Photos 1-5 viewed (SE oblique, entry detail, north oblique; outbuildings NOT modelled). Ca.1863 two-story frame Italianate-eclectic 'peach house': ell plan, 3-bay main block + long service wing right rear, very low-pitched roofs hipped in front/gabled on wing, deep bracketed eaves, 4/4 sash (narrow casement pair centre 2nd story), shallow-arched 2nd-story surrounds to frieze, corner pilasters, small centred low portico on two pairs squared Tuscan posts, Greek Revival entry sidelights/transom double doors, 6/6 wing windows, screened shed porch south side of wing. MATCH top exact-name polygon-overlap score 55 dist 102.3m (polygon) area 212.1. Frame u NE, v NW; main block v -8.38..-1.97 u -4.5..8.32, wing v -1.97..11.33 u -1.5..8.2; facade south v=-8.38. Anchor unverified.

Identity confidence: confident - exact name, polygon overlap 1.00; dist is to polygon point, not building. Chosen GERS b11b41fd-9eac-4358-88a7-a3594aa8f51f v2,
score 55.0, dist 102.3 m, area 212.1 m2,
Overture height 4.793370246887207, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Peterson and Mustard's Hermitage Farm",
evidence ['polygon-overlap 1.00 of footprint', "name-sim 1.00 'Peterson and Mustard's Hermitage Farm'"]. NRHP point [-75.5698359492004, 39.29229422737724] (never the anchor).
Anchor = footprint ring vertex-mean (-75.56948074285715, 39.29129471428571), unverified.
No Mapillary used; NPS photos sufficient. Cache: cache-K5 (Text/Photos PDFs, extracted text, photo sheets).

Form modelled: 2-story peach house, low hip main block, centred portico, long rear service wing with screened porch.
Footprint problem: L-outline 212m2 fits ell plan well; wing width/porch split inferred.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.8 m, total 8.2 m. Main eave 6.8/low hip top 8.2m, wing ridge 7.8m from Photos 1,3 (nearly flat peach-house roof); Overture height 4.79m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

- L-outline 212m2 fits ell plan well; wing width/porch split inferred.
- Anchor unverified; heights from photo proportions, not measured.
- Judge review pending (held).

## Stage 5 (fix round, judge KJ10 HELD 3.4)
Addressed largest discrepancy: roofs flattened to near-flat peach-house
pitch — main hip top 8.2→7.45 m (eave 6.8), wing gable ridge 7.8→6.95 m
(eave 6.2), chimneys lowered to small stubs above the roofs (7.9/7.5 m).
Portico widened 3.4→4.6 m with flat entablature + near-flat cap instead
of the narrow hipped porch, paired squared columns retained, steps
widened. Screened wing porch rebuilt under a single flat shed slab with a
screen plane, removing the triangular shed fragments. Regression check:
3-bay facade, arched upper surrounds and wing 6/6 rhythm unchanged and
regular; all changes from Photos 1-3/text. Ran no-args OK (1450 tris),
copied candidate.gltf to rounds/stage-5.gltf, rendered and viewed both
obliques: low roofs, wide flat portico and screened porch slab read
correctly, no porch fragmentation.

## Judge reviews

# Judge KJ10 — 82001027 Peterson and Mustard's Hermitage Farm (independent, did not sculpt)
Final scores: 3.0/3.5/3.0/3.5/4.0 = 3.4
Verdict: HELD
Largest discrepancy: Near-flat peach-house roofs render as steep dark hip/gable masses and the wide flat 4-column portico is undersized as a narrow hipped porch.
footprintProblem: none
Justification: Massing/roof 3.0 — ell plan, 3-bay main block and long rear service wing correct, but main hip and wing gable are far more prominent/steep than the very low-pitched roofs in Photos 1/3. Openings/bays 3.5 — regular 3-bay facade, centre casement pair, arched 2nd-storey surrounds and wing 6/6 rhythm coded; no regularity regression. Features 3.0 — bracketed cornice, corner pilasters, chimneys and screened wing porch present, but portico width/roof and porch fragmentation (triangular shed pieces in render) weaken identity. Materials/color 3.5 — pale clapboard, dark roof, trim plausible vs B/W photos. Footprint fit 4.0 — exact-name L outline 212.1 m2 fits ell plan; wing/porch split inferred, anchor unverified.
Identity: Confident — exact Overture name, polygon overlap 1.00; not wrong-building, outbuildings correctly excluded.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: Dark roof planes still read as a distinct hip/gable rather than the near-flat peach-house roofs, and chimneys are wall-coloured stubs.
footprintProblem: none
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 match); rendered and compared with cache-K5 Photos 1-3/text (outbuildings excluded). Stage-5 fix addressed the prior largest discrepancy: main hip flattened (eave 6.8/top 7.45 m), wing gable ridge lowered to 6.95 m, portico widened to 4.6 m with flat entablature/near-flat cap on paired squared columns, screened wing porch rebuilt under a single flat shed slab with no triangular fragments. Massing/roof 3.5, openings/bays 3.5 (regular 3-bay facade, centre casement pair, arched upper surrounds, wing 6/6 rhythm; no regularity regression), features 3.5 (bracketed cornice, corner pilasters, wide portico, screened porch), materials/color 3.5 (pale clapboard/dark roof vs B/W photos), footprint fit 4.0 (exact-name L outline 212.1 m2 fits ell plan; wing/porch split inferred, anchor unverified). Identity: confident — exact Overture name, polygon overlap 1.00; not wrong-building. No complexity added without evidence; silhouette now low-roofed as photographed.
