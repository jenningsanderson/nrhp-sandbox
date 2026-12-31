---
nrhp_ref: 99000401
name: Fenn--Bullock House
state: utah
county: uintah
city: Vernal
address: 388 W 100 N
gers_id: a58979a9-94be-4ca4-8d19-c6dc40f4ca8d
overture_version: 1
status: held
lon: -109.53589790000001
lat: 40.45725768333333
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000401.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000401.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000401
anchor:
  lon: -109.53589790000001
  lat: 40.45725768333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a3acdf4c4c625bc0431b800d883a4440b573f5be4c625bc085dcfb0a883a44409d3127c34c625bc021ad31e8843a4440c2df2f664b625bc05131cedf843a4440c2df2f664b625bc043b92352893a4440a3acdf4c4c625bc043b92352893a4440a3acdf4c4c625bc0431b800d883a4440
  bbox:
  - -109.5359352
  - 40.45718
  - -109.535852
  - 40.4573157
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 99000401 — Fenn--Bullock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Fenn/Bullock House (c.1901): one-and-a-half-story wood-frame drop-siding side-passage house on stone foundation, narrow gable end south to street; south facade steps forward through hipped-roof octagonal bay (three 1/1 sashes, recessed panels below) attached to larger gabled bay with triangular pediment and coupled window, main gable with octagon shingles and lattice, recessed Eastlake wrap porch south-to-east on three columns + two engaged with spindled frieze/balustrade, brick chimneys center wing and west. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Score 34.4 with margin, 5.6 m, 95 m2, 7.0x15.0 m narrow N-S plan convergent with side-passage gable-to-street; larger neighbours west/east rejected.
Anchor = footprint ring vertex-mean (-109.53589790000001, 40.45725768333333), never the NRHP
point [-109.53592231299996, 40.45713011400005]. Footprint 94.6 m2, dist 5.6 m,
score 34.4, sources ['OpenStreetMap'], name None.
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

Heights: eave 4.8 m, total 7.8 m. Eave 4.8/ridge 7.8 m 1.5-story photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

stepped south facade clarified: octagonal bay three 1/1 sashes on flat/angled faces with recessed panels, larger gabled bay behind with triangular pediment and coupled sash, lattice gable panel; Eastlake wrap porch balustrade/frieze continuous south-to-east with column capitals; regular side sash both levels. Regression/detail: bay faces flat, openings regular.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 99000401 Fenn--Bullock House (uintah, Utah)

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
- Materials/color: 4/5
- Footprint fit: 4/5

Final scores: 3/2/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Stepped south facade (hipped octagonal bay then gabled bay with pediment/coupled window) and Eastlake wrap porch detail are token; openings sparse.
footprintProblem: none

## Fix instructions (next round)

- Model octagonal bay three 1/1 sashes + recessed panels, larger gabled bay behind with pediment.
- Wrap porch south-to-east: columns, spindled frieze/balustrade, lattice/octagon shingles in main gable.
- Regular side openings, brick chimneys, white drop siding/stone foundation.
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

Re-judge scores: 3/2/3/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Stepped south facade (hipped octagonal bay then gabled bay with pediment/coupled window) remains token and openings are sparse, despite improved Eastlake porch frieze/balustrade.
footprintProblem: none
Regression check: Stage 5 porch detail is evidence-based and regular, no regression; facade stepping/openings still below bar.
