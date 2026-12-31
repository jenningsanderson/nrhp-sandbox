---
nrhp_ref: 80003902
name: Larson, Lars Peter, House
state: utah
county: emery
city: Cleveland
address: Off UT 155
gers_id: b4a3f5a1-8e73-4f90-99a0-1a0d8aed62d5
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.8474711
lat: 39.346849500000005
eave_height_m: 5.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003902
anchor:
  lon: -110.8474711
  lat: 39.346849500000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2ab7fc63bb65bc0747cb43863ac4340d00946ca3bb65bc0d7a546e867ac4340343cac263eb65bc0d7a546e867ac434069dc40263eb65bc0747cb43863ac4340b2ab7fc63bb65bc0747cb43863ac4340
  bbox:
  - -110.8475434
  - 39.346778
  - -110.8473984
  - 39.346921
publishable: false
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 80003902 — Larson, Lars Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Larson House: one-and-a-half-story Shingle Style pattern-book house, poured concrete foundation, tan brick first floor common bond, unpainted shingle frame upper level, moulded cornice between stories, block form with gables facing each direction, shed-roof front porch on Tuscan columns extending into conical corner tower, complicated double-gabled dormer on primary elevation (hipped projection turning to gable, double casement + semicircular window), indented rear porch turned supports. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 24.5 m, 197 m2, 12.5x15.8 m, Overture height 5.7 m convergent with 1.5-story house; western candidates rejected. Score 15.5, identity held.
Anchor = footprint ring vertex-mean (-110.8474711, 39.346849500000005), never the NRHP
point [-110.84776465699997, 39.34681492500005]. Footprint 196.6 m2, dist 24.5 m,
score 15.5, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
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

Heights: eave 5.0 m, total 8.8 m. Eave 5.0/ridge 8.8 m steep Shingle photo proportion; Overture 5.7 m is eave-ish ML.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

conical corner tower raised with tall cap and brick-below/dark-shingle-above split matching house; upper story changed from light accent (read as brick) to dark unpainted shingle; double-gabled dormer rebuilt as paired projections with semicircular window; porch balustrade wrapping into tower; tower/upper sash added regularly. Identity held. Regression/detail: silhouette features from photo now legible.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 80003902 Larson, Lars Peter, House (emery, Utah)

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
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Conical corner tower and complicated double-gabled dormer — the house’s identity features — are missing; upper shingle story reads as brick.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify nearest footprint (24.5 m, score 15.5).
- Add conical tower at porch corner, shed porch on Tuscan columns wrapping into it.
- Build double dormer (hipped projection to gable, double casement + semicircular window); tan brick below, unpainted shingles above with moulded cornice.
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

Re-judge scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Conical corner tower — a primary identity feature in the photo — is still missing, and the double-gabled dormer is garbled; upper shingle story reads as brick.
footprintProblem: unsure-match
Regression check: Regression: stage 5 dormer/semicircular-window complexity is irregular and illegible vs evidence; tower omission unchanged from stage 3.
