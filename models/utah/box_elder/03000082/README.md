---
nrhp_ref: 03000082
name: Jeppson--Reeder House
state: utah
county: box_elder
city: Brigham City
address: 631 North Main
gers_id: 2be9723f-7eec-4418-8707-c18b3d0b2c36
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01587119999999
lat: 41.523494525000004
eave_height_m: 4.7
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000082
anchor:
  lon: -112.01587119999999
  lat: 41.523494525000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a45d3b0705015cc0999eb0c403c344409237651305015cc0a7fcb50600c34440bd1b0b0a03015cc030849cf7ffc24440cf41e1fd02015cc0b7e56db603c34440a45d3b0705015cc0999eb0c403c34440
  bbox:
  - -112.0159348
  - 41.5234365
  - -112.0158076
  - 41.5235525
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 03000082 — Jeppson--Reeder House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1895 brick one-and-one-half-story Victorian Eclectic cross-wing, projecting wing north, wrap-around porch with turned columns/fan brackets, two original entrance doors, shingle-pattern (diamond/fish-scale) gable ends, bracket at each cornice return, arched brick window headers; c.1910 one-and-one-half-story ell west doubling floor space, shallower gable. Photos p.1 viewed.

## Match decision

Top candidate 0.2 m, score 39.8, 131 m2, margin 15.9; accepted.
Anchor = footprint ring vertex-mean (-112.01587119999999, 41.523494525000004),
never the NRHP point [-112.01593637799999, 41.52345413900008]. Footprint 130.9 m2,
dist 0.2 m, score 39.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.7 m, total 7.8 m. Eave 4.7/ridge 7.8 m from photo proportion; Overture height 6.19 m between eave/ridge.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Lowered west/north ell gable pitch (7.2→6.7 m); shingle-course bands on gable ends; enlarged turned columns with fan brackets/motifs; arched brick window headers; both entrance doors enlarged.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 03000082

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 3.5 (mean 3.20)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Cross-wing + wrap porch read, but diamond/fish-scale shingle gables, fan brackets, arched brick headers and two entrances are weak; west ell roof oversized.

Fixes (next round, stage 5+): Shingle-pattern gable ends; turned columns/fan brackets; arched headers; both entrance doors; lower ell gable pitch.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Shingle gable bands read as horizontal slats/louvers rather than diamond/fish-scale pattern; fan brackets/arched headers weak.
footprintProblem: none

Justification: Wrap porch, both entrances, lowered ell pitch improved; slat bands are a mild over-complication regression. Below bar.
