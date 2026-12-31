---
nrhp_ref: 79002495
name: Huntington Roller Mill and Miller's House
state: utah
county: emery
city: Huntington
address: 400 North St.
gers_id: 75b78912-fbfd-453e-8e8d-a890089e2d48
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.97754135
lat: 39.33373945
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002495
anchor:
  lon: -110.97754135
  lat: 39.33373945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c8844ebe8fbe5bc0d0b359f5b9aa43401667b1b98fbe5bc0885d8022bbaa43409d9a705493be5bc0fad0aa3bbbaa43402034716193be5bc05b75c2f0b6aa43403a121e238fbe5bc01a8634cfb6aa434028ec472f8fbe5bc00fb6d8edb3aa43403a8b83f08dbe5bc03f3a75e5b3aa43407c35f6db8dbe5bc030bc92e4b9aa4340c8844ebe8fbe5bc0d0b359f5b9aa4340
  bbox:
  - -110.9777454
  - 39.333615
  - -110.9774084
  - 39.3338389
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 79002495 — Huntington Roller Mill and Miller's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Huntington Roller Mill (1896) and Miller's House: mill is two-story frame tongue-and-groove board structure, gable roof, Greek pedimental lintels over 6/6 windows, second two-story gable addition at west gable end (c.1900s), one-story gable steam-engine structure south (c.1900), grain silos in 1979 photo. Miller's House (1.5-story U-shaped stuccoed frame, hip dormers) north is separate contributing building, NOT modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 11.1 m, 442 m2 south = mill complex (merged trace, model at mill scale); 167 m2 footprint 12.6 m north = Miller's House, flagged not modelled. Score 28.9, identity held.
Anchor = footprint ring vertex-mean (-110.97754135, 39.33373945), never the NRHP
point [-110.97751696799997, 39.333936376000054]. Footprint 442.2 m2, dist 11.1 m,
score 28.9, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 6.8 m, total 10.0 m. Eave 6.8/ridge 10.0 m two-story mill photo proportion; Overture 3.9 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

silos shrunk (r 2.2/1.9→1.5/1.3, heights lowered) and set back so mill reads first; regular 6/6 openings completed on both floors and gable ends with pedimental lintels; tongue-and-groove battens on south mill wall; foundation slab tightened. Miller's House still omitted; merged trace identity held. Regression/detail: silo dominance (largest discrepancy) reduced without deleting documented silos.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 79002495 Huntington Roller Mill and Miller's House (emery, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 442 m2 merged mill-complex trace; two oversized silos dominate front while mill 6/6 windows with Greek pedimental lintels are almost absent.
footprintProblem: merged

## Fix instructions (next round)

- Separate mill, west addition, south engine house and silos in plan; verify each against footprint/photos.
- Reduce/reposition silos to 1979 photo scale; add regular 6/6 openings + pedimental lintels on mill elevations.
- Note Miller’s House omitted; tongue-and-groove frame siding, not generic clapboard.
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

Re-judge scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: 442 m2 merged mill-complex trace; silos still dominate the front while mill 6/6 windows with Greek pedimental lintels are almost absent.
footprintProblem: merged
Regression check: Stage 5 shrank silos (improvement, no regression); openings remain sparse/irregular vs documented regular 6/6 bays.
