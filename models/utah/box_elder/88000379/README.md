---
nrhp_ref: 88000379
name: Fryer Hotel
state: utah
county: box_elder
city: Deweyville
address: 3274 W. 11300 North
gers_id: fdadc622-c902-49b4-959c-75588c7965b9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.09699060000001
lat: 41.71555948333333
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000379
anchor:
  lon: -112.09699060000001
  lat: 41.71555948333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004a86d2cd34065cc0cac749bc97db444015e63dce34065cc0d641b9c898db44405bbd796036065cc06a0190c998db44405bbd796036065cc096babfd595db44401500e31934065cc02a7a96d695db44404ba0771934065cc05f8720bd97db44404a86d2cd34065cc0cac749bc97db4440
  bbox:
  - -112.0970689
  - 41.7155101
  - -112.0969299
  - 41.7156002
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000379 — Fryer Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1902-03 Fryer Hotel: two-story brick central-passage house/hotel, Greek Revival/Victorian Eclectic, gable roof with returns over main block broad side to street, five-bay facade symmetrical above/asymmetrical below (door to one side), segmental window arches, one-story two-bay brick addition NE corner flat roof + decorative brickwork, two-story gable cross-wing rear NW. Photos p.1 viewed (SE corner).

## Match decision

Top candidate 8.5 m, score 31.5 (<34), 102 m2, margin 27.5; <=25 m rule, size converges with two-story block+addition; identity held.
Anchor = footprint ring vertex-mean (-112.09699060000001, 41.71555948333333),
never the NRHP point [-112.09685277599999, 41.71554951600007]. Footprint 102.2 m2,
dist 8.5 m, score 31.5, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.0 m. Eave 6.6/ridge 9.0 m from photo proportion (two stories); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Strict five-bay upper rhythm with segmental arch heads, offset door below; flat-roof two-bay NE addition given decorative brick band/parapet and arched bays; rear cross-wing given walls under its previously floating roof, separating it from the main block. Identity (score 31.5) remains held.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 88000379

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.80)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Two-story gabled block, NE addition and rear cross-wing partially read, but five-bay symmetry (asymmetrical below), segmental arches and decorative brickwork are weak.

Fixes (next round, stage 5+): Strict five-bay upper rhythm, offset door below; segmental arches; flat-roof two-bay addition with brick detail; rear cross-wing separation. Verify identity (score 31.5).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Five-bay facade (rot3) and NE addition read, but segmental arches/decorative brickwork weak; identity score 31.5 unproven.
footprintProblem: unsure-match

Justification: Rear cross-wing walls fixed floating roof; no regression. Identity-held.
