---
nrhp_ref: 262457
name: Watkins, William L. and Mary, House
state: utah
county: box_elder
city: Brigham City
address: 74 N. 100 E
gers_id: 4d42d22c-2f84-473a-bfbb-edfa017d5ac8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01387536
lat: 41.51211302
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000471
anchor:
  lon: -112.01387536
  lat: 41.51211302
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002d431cebe2005cc0b33a83d08bc1444051a96d1ee2005cc00639ded38bc14440f7a52325e2005cc0458c8d2f90c14440c172840ce4005cc0b0ccb62e90c1444044f57b07e4005cc04c2723788dc14440911cfa38e4005cc0b8674c778dc144403e1e9f35e4005cc03bc269c18bc14440d3c9085ee3005cc08fc0c4c48bc144403e0a325de3005cc0e234e95b8bc14440988345eae2005cc00cb4965d8bc144402d431cebe2005cc0b33a83d08bc14440
  bbox:
  - -112.0139296
  - 41.5120654
  - -112.0138012
  - 41.5122127
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000471 — Watkins, William L. and Mary, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1862 one-and-one-half-story adobe/stucco Gothic Revival cross-wing dwelling with rear lean-to; west primary facade projecting wing gable end to 100 East, porch across flanking wing on four posts covering entrance+two windows, 6/6 double-hung sash, two gabled dormers east, lean-to east rear with two doors/windows and dormer above. Photos p.1 viewed.

## Match decision

Point-in-footprint, score 90, 152 m2, margin 63.5; top candidate accepted.
Anchor = footprint ring vertex-mean (-112.01387536, 41.51211302),
never the NRHP point [-112.01384185799998, 41.512123649000046]. Footprint 152.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.2 m. Eave 4.4/ridge 7.2 m from photo proportion (1.5-story cross wing); Overture height 3.20 m ML rejected as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Separated rear lean-to with a trim joint and lower shed roof; solid porch roof on four enlarged posts over entrance and two windows; regular 6/6 sash rhythm completed south/east; dormer cheek/sill trim and barge brackets added.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 01000471

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 4.0 (mean 3.30)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Cross-wing massing and east dormers read, but west porch on four posts and rear lean-to merge into main volume; 6/6 sash rhythm sparse.

Fixes (next round, stage 5+): Separate lean-to volume/roof; clearer porch posts/roof over entrance+two windows; regular 6/6 sash; dormer cheeks/barge detail.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: West porch and rear lean-to still merge into main cross-wing volume; dormers/6/6 rhythm sparse.
footprintProblem: none

Justification: Lean-to separation and porch posts improved; roof planes show panelization seams but silhouette unchanged. Just below bar.
