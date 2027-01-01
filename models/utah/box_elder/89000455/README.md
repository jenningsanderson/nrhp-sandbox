---
nrhp_ref: 89000455
name: Granary of the Relief Society
state: utah
county: box_elder
city: Brigham City
address: 100 North 400 East
gers_id: 8af1e743-7413-44ad-8ce0-41fb5660e89b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.0091564
lat: 41.512649425
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000455
anchor:
  lon: -112.0091564
  lat: 41.512649425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef4d78ae94005cc0ae6763809fc14440b9173d5c97005cc0a862748a9fc144407d72b96697005cc0c72533839dc144406db477a194005cc03e703a6e9dc14440ef4d78ae94005cc0ae6763809fc14440
  bbox:
  - -112.0092408
  - 41.5126169
  - -112.0090717
  - 41.5126813
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000455 — Granary of the Relief Society

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1877 Relief Society Granary: rectangular one-story single-cell field-stone storage building 44x22 ft, roughly dressed mortared stone foundation/walls, no windows, single central doorway north facade, asphalt-shingled gable roof, frame gable ends with small ventilation window each. Photo p.1 viewed (SW corner).

## Match decision

Top candidate 15.4 m, score 24.6, 96 m2 14.2x7.1 m vs documented 13.4x6.7 m exact size convergence, margin 12.7; <=25 m rule, identity held (low score).
Anchor = footprint ring vertex-mean (-112.0091564, 41.512649425),
never the NRHP point [-112.00893775599997, 41.51270722500004]. Footprint 95.8 m2,
dist 15.4 m, score 24.6, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.6 m. Eave 3.6/ridge 5.6 m from photo proportion vs 22 ft width; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Field-stone material: wall texture changed stucco→stone and wall colour greyed; spurious horizontal coursing bands removed; single central north door enlarged with lintel; frame gable ends with board courses and enlarged vent windows; eave plate added. Identity remains held (15.4 m, score 24.6).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 89000455

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 4.0, openings/bays 3.5, features 3.0, materials/color 2.5, footprint fit 3.0 (mean 3.20)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Simple windowless gabled granary form is correct and size matches 44x22 ft, but field-stone walls are textured as stucco with spurious horizontal bands; central north doorway/vent windows weak.

Fixes (next round, stage 5+): Field-stone material/colour, remove banding; single central north door, frame gable ends each with small vent window. Confirm identity (15.4 m, score 24.6).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: HELD
Largest discrepancy: Simple windowless granary form/size correct and stone material fixed, but identity (15.4 m, score 24.6) unproven in cache.
footprintProblem: unsure-match

Justification: Central north door, frame gable vents verified rot2/rot3; spurious banding removed, no regression. Scores meet bar but identity-held.
