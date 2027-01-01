---
nrhp_ref: 71000842
name: Corinne Methodist Episcopal Church
state: utah
county: box_elder
city: Corinne
address: Corner of Colorado and S. 600 Sts.
gers_id: df9c8c39-5bf2-4d0b-9472-e548b1d533c3
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.11201960833334
lat: 41.547508908333334
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000842.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000842.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000842
anchor:
  lon: -112.11201960833334
  lat: 41.547508908333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a9b008b42a075cc0c7a98c3512c6444014afb2b629075cc0cbcae5f516c6444026a4da4c2a075cc0a1a75c3c17c64440cd727e2f2a075cc077e0f7ca17c6444091f870242b075cc088a70d3d18c6444085059c4a2b075cc035c3578517c6444096e3bace2b075cc0a66494c217c644401fad20bc2c075cc0201d684f13c6444001dc2c5e2c075cc0e432c92313c64440079964e42c075cc0f73361a010c6444043b74da72b075cc010bee60b10c6444079b6a2282b075cc0914e136c12c64440a9b008b42a075cc0c7a98c3512c64440
  bbox:
  - -112.112115
  - 41.5473647
  - -112.111921
  - 41.5476147
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000842 — Corinne Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Corinne Methodist Episcopal Church: one-story rectangle 26x50 ft exclusive of vestibule, salmon-buff brick common bond, gabled wood-shingle roof, later wood-frame vestibule at north front, Gothic-arch paired front doors under glass transom, lancet double-hung windows obscure glass, chimneys in east/west walls, small louvered wooden belfry with bell on front gable. Photo p.1 viewed (looking south).

## Match decision

Named candidate 'Methodist Episcopal Church', 9.1 m, score 52.6, 247 m2; nearer unnamed 188 m2 (5.5 m) east rejected - name convergence wins, but footprint is ~2x 26x50 ft church (merged/oversize trace), identity/footprint held; church modelled at documented size within trace.
Anchor = footprint ring vertex-mean (-112.11201960833334, 41.547508908333334),
never the NRHP point [-112.11189454999999, 41.54742556900004]. Footprint 247.1 m2,
dist 9.1 m, score 52.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Methodist Episcopal Church. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.8 m. Eave 4.6/ridge 7.4, belfry 7.8+ m from photo vs 26 ft width; Overture height 4.28 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Church kept at documented 26×50 ft centred in the oversize/merged trace (excess flagged, not modelled); larger louvered belfry (to 8.6 m, cap 10.0 m, TOTAL updated) with louvers on four faces; wood vestibule corner boards; paired Gothic doors with transom band; lancet windows and wall chimneys enlarged. Re-match for an unmerged footprint still owed.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 71000842

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.0 (mean 2.60)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: merged-footprint

Largest discrepancy: Church rectangle, vestibule and belfry read only weakly; lancet windows/paired Gothic doors sparse, belfry small. Footprint 247 m2 is ~2x documented 26x50 ft church — merged/oversize trace, not merely unsure identity.

Fixes (next round, stage 5+): Keep church at documented size centred in trace, flag excess; larger louvered belfry; wood vestibule, paired Gothic doors/transom, lancet windows, wall chimneys. Re-match search for unmerged footprint.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 247 m2 footprint is ~2x documented 26x50 ft church (merged/oversize); belfry/vestibule/lancets read weakly.
footprintProblem: merged-footprint

Justification: Church kept at documented size in trace, louvered belfry enlarged; no regression. Identity/footprint-held, re-match owed.
