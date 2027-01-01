---
nrhp_ref: 84000146
name: Garland Carnegie Library
state: utah
county: box_elder
city: Garland
address: 86 W. Factory St.
gers_id: c965bd57-acf1-471a-bd77-bad64b627520
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.16376645
lat: 41.741241099999996
eave_height_m: 5.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000146
anchor:
  lon: -112.16376645
  lat: 41.741241099999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d07bded780a5cc0ff9cddb5dfde4440276728ee780a5cc07a562d44e2de44402510655e7d0a5cc07a562d44e2de4440ef6fd05e7d0a5cc0ff9cddb5dfde44405d07bded780a5cc0ff9cddb5dfde4440
  bbox:
  - -112.163902
  - 41.7412021
  - -112.1636309
  - 41.7412801
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000146 — Garland Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1914 Garland Carnegie Library: one-story brick rectangular building, raised basement, flat roof, Classical Revival: symmetrical five-bay south facade with projecting central entrance pavilion, Ionic-variant pilasters, pronounced dentilled cornice + parapet, two-pane windows with four-pane transoms, ends two bays with oblong three-part windows, rear five bays. Photo p.1 viewed (SE corner).

## Match decision

Top candidate 0.2 m, score 39.8, 194 m2 22.8x8.6 m, margin 10.2; long rectangle converges with five-bay library. Accepted.
Anchor = footprint ring vertex-mean (-112.16376645, 41.741241099999996),
never the NRHP point [-112.16367359299994, 41.74128211900006]. Footprint 194.1 m2,
dist 0.2 m, score 39.8, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.4 m, total 6.2 m. Eave/parapet 5.4, total 6.2 m from photo (one story, raised basement); Overture height 5.34 m matches.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Projected central pavilion further south with pediment; enlarged Ionic-variant pilasters/capitals; dentilled cornice with brackets and parapet (flat roof kept flat); five-bay two-pane windows with transoms, end three-part windows; centred broad stair widened.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 84000146

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Long flat-roof library reads, but projecting central pavilion, Ionic-variant pilasters, dentilled cornice/parapet and five-bay symmetry are weak; entrance stair misplaced-looking in render.

Fixes (next round, stage 5+): Project central pavilion on south facade; pilasters, dentilled cornice, parapet; five-bay two-pane/transom windows, end three-part windows; centred broad stair.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Central pavilion/stair now read (SE) but Ionic pilasters/dentilled cornice remain faint; flat roof slab dominates.
footprintProblem: none

Justification: Five-bay rhythm and end three-part windows verified; no regression. Below bar.
