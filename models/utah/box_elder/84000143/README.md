---
nrhp_ref: 84000143
name: Brigham City Carnegie Library
state: utah
county: box_elder
city: Brigham City
address: 26 E. Forest St.
gers_id: 7dedeb3a-aaa1-4257-84e1-2bcfc350f4a3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.01467947777778
lat: 41.51069827777778
eave_height_m: 5.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000143
anchor:
  lon: -112.01467947777778
  lat: 41.51069827777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000001febf362f2005cc071d75c7f5cc14440ef66576bf2005cc0370d9b125ac14440fe8579eaec005cc0fc22fce659c1444028c00bb6ec005cc04c93ad8960c14440ebb2f391ef005cc0d548a69e60c1444050d72489ef005cc0d989dc1d63c14440d7f6764bf2005cc0f7feab3363c14440a26deb5df2005cc0b2648ee55dc1444060ac6f60f2005cc0067d8e345dc144401febf362f2005cc071d75c7f5cc14440
  bbox:
  - -112.0147961
  - 41.5105561
  - -112.0144477
  - 41.5108399
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000143 — Brigham City Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1915 Brigham City Carnegie Library: one-story brick Prairie Style rectangular building, raised basement, flat roof, horizontal emphasis, west facade with brick piers framing entrance and corners, contrasting white bands, geometric cross patterns/terra-cotta squares on piers, rectangular windows, broad entrance stair. Photo p.1 viewed (west facade). Later library addition within footprint trace modelled only as low rear volume, flagged.

## Match decision

Named candidate 'Brigham City Library', 11.6 m, score 48.8, 752 m2; name convergence decisive but trace includes later addition (merged), footprint held; historic block modelled west, low addition east.
Anchor = footprint ring vertex-mean (-112.01467947777778, 41.51069827777778),
never the NRHP point [-112.01489769999995, 41.510673190000034]. Footprint 751.7 m2,
dist 11.6 m, score 48.8, sources ['OpenStreetMap'],
name Brigham City Library. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 6.0 m. Eave/parapet 5.2, total 6.0 m from photo (one story on raised basement); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Subordinated/shrunk the later addition (3.3 m, narrower) and foregrounded the historic Prairie west block: enlarged brick piers with cross/terra-cotta accent squares, stronger white bands, rectangular window groups, broad entrance stair widened. Merged-footprint flag retained.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 84000143

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 2.0 (mean 2.40)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: merged-footprint

Largest discrepancy: Later addition volume dominates; historic Prairie block brick piers, white bands, terra-cotta squares, entrance and broad stair do not read. 752 m2 named trace includes addition — merged footprint.

Fixes (next round, stage 5+): Subordinate/shrink addition, foreground historic west block; piers with cross/terra-cotta pattern, white bands, rectangular window groups, broad entrance stair.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Later addition still dominates 752 m2 merged trace; historic Prairie west block piers/white bands/terra-cotta/stair barely read under slab roofs.
footprintProblem: merged-footprint

Justification: Addition subordinated and west piers/stair enlarged vs stage 3, but massing/features still fail. Footprint-held merged.
