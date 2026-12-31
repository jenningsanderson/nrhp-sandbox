---
nrhp_ref: 100010522
name: Wong Sing Warehouse
state: utah
county: uintah
city: Fort Duchesne
address: 7267 E. US-40/191
gers_id: 680d9bad-ced0-499c-a010-1310392f0b36
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.8637835
lat: 40.302557275
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010522
anchor:
  lon: -109.8637835
  lat: 40.302557275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000076f5cf7847775bc023eefb81bc264440934d5e0949775bc023eefb81bc2644408d1a5def48775bc0c0f27bf6b726444076f5cf7847775bc06cc60ecfb726444076f5cf7847775bc023eefb81bc264440
  bbox:
  - -109.8638328
  - 40.3024844
  - -109.8637373
  - 40.3026278
publishable: false
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 100010522 — Wong Sing Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Wong Sing Warehouse, Fort Duchesne (listed 2024): nomination Text and Photos PDFs not digitized at NPS (placeholder PDFs), so form is inferred only from warehouse type and the 8.1x15.9 m footprint: single-story rectangular warehouse, gable roof, large loading door, sparse small windows. Materials/heights are labelled inference, to be revised when nomination is posted. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Score 38.4 with margin, 1.6 m, 122 m2; match strong, form evidence weak (no nomination).
Anchor = footprint ring vertex-mean (-109.8637835, 40.302557275), never the NRHP
point [-109.863723, 40.302539000000024]. Footprint 122.2 m2, dist 1.6 m,
score 38.4, sources ['OpenStreetMap'], name None.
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

Heights: eave 4.6 m, total 6.8 m. Eave 4.6/ridge 6.8 m inferred warehouse proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

REGRESSION REMOVAL, no new detail: nomination text/photos still not digitized in cache-ut3, so undocumented side windows, north door, trim band and clapboard material claim were removed; neutral stucco/grey palette, footprint-rooted gable volume and single loading door explicitly labelled inference in sculpt.py/README. Form/materials remain unverified pending nomination/field imagery — do not read stage 5 as evidence-based.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 100010522 Wong Sing Warehouse (uintah, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 1/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 2/2/1/2/4 = 2.20
Verdict: HELD
Largest discrepancy: No digitized nomination text/photos: gable warehouse form, loading door, windows and materials are invented inference, however strong the footprint match.
footprintProblem: none

## Fix instructions (next round)

- Obtain nomination/photos or field imagery before claiming form/materials; label inference in model metadata.
- Verify roof form, door/window placement, siding and height from evidence; revise generic clapboard.
- Keep footprint; do not add undocumented features.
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

Re-judge scores: 2/2/1/2/4 = 2.20
Verdict: HELD
Largest discrepancy: No digitized nomination text/photos: gable warehouse form, loading door, windows and materials remain invented inference, however strong the footprint match.
footprintProblem: none
Regression check: Stage 5 simplified openings further; no complexity regression, but features score stays at inference floor.
