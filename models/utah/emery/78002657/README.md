---
nrhp_ref: 78002657
name: Castle Dale School
state: utah
county: emery
city: Castle Dale
address: 100 North and 100 East
gers_id: bb6f040f-e0f7-480e-ad6d-29eb1656f6c9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.0181902125
lat: 39.2139696625
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002657
anchor:
  lon: -111.0181902125
  lat: 39.2139696625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003e59d6a22ac15bc0cc457c27669b43403e59d6a22ac15bc01ad58e87639b434067a7d5462bc15bc01ad58e87639b43409c476a462bc15bc04cc1bfad609b4340a30d767929c15bc04cc1bfad609b4340d9ad0a7929c15bc0b50f1e12639b4340218e1ab828c15bc0b50f1e12639b4340d3abb7bc28c15bc03786a526669b43403e59d6a22ac15bc0cc457c27669b4340
  bbox:
  - -111.0182664
  - 39.2138879
  - -111.0181103
  - 39.214055
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 78002657 — Castle Dale School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Castle Dale School (1907, later City Hall): native stone and locally manufactured beige/tan brick, original two-story portion with four classrooms per floor, truncated hip roof gentle pitch, main entrance east with later porch, arched ground-floor openings and rectangular upper windows, 1920s auditorium/gymnasium west in same brick with flat roof and front entrance (only partly in footprint, flagged). Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 14.2 m, 186 m2, 13.5x18.5 m; named Castle Dale Public Library 338 m2 south rejected as separate building. Score 25.8, identity held; gym addition may be outside trace.
Anchor = footprint ring vertex-mean (-111.0181902125, 39.2139696625), never the NRHP
point [-111.01798298999995, 39.21404589900004]. Footprint 186.2 m2, dist 14.2 m,
score 25.8, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 7.0 m, total 9.4 m. Eave 7.0/ridge 9.4 m two-story school photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

added the missing pedimented central east entrance bay (arched upper triple, flat canopy on two columns) replacing the generic hip porch; rusticated corner quoins from photo; gym/auditorium west wall given arched openings, door and its own parapet band but NOT presented as verified whole complex — identity/footprint remains held. Regression/detail: porch complexity reduced, bay rhythm kept regular.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 78002657 Castle Dale School (emery, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity/footprint unresolved (186 m2 trace, score 25.8, 1920s auditorium/gymnasium west only partly in footprint) and the pedimented central east entrance bay is missing.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify identity and whether gym/auditorium is inside trace before adding detail; do not present trace as whole complex.
- Add central entrance bay/pediment, arched ground-floor rhythm and rectangular upper windows at photo count/spacing.
- Distinguish native stone vs beige/tan brick zones; reduce generic porch.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity/footprint still unresolved (186 m2 trace, score 25.8, 1920s auditorium/gymnasium west only partly in footprint) and the pedimented central east entrance bay is still missing.
footprintProblem: unsure-match
Regression check: Stage 5 quoins and smaller porch are evidence-based, no regression; window rhythm regular, gym mass still absent.
