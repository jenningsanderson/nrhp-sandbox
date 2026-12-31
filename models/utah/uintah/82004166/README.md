---
nrhp_ref: 82004166
name: Curry, Lewis, House
state: utah
county: uintah
city: Vernal
address: 189 S. Vernal Ave.
gers_id: bc951fee-3ab6-448e-8f64-2bfdd942727a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.527966075
lat: 40.444141275
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004166
anchor:
  lon: -109.527966075
  lat: 40.444141275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ec4d21bc9615bc0188ff74fdc384440b08b474ecb615bc04e469561dc384440b08b474ecb615bc00f8354e5d638444004aa7f10c9615bc00f8354e5d63844405ec4d21bc9615bc0188ff74fdc384440
  bbox:
  - -109.5280338
  - 40.4440581
  - -109.527897
  - 40.4442255
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 82004166 — Curry, Lewis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Curry House (1910): large two-story brick T-plan house, two long narrow rectangles offset making projecting facades front (west) and rear, multiple hip roof re-covered wood shingles, rectangular projecting bay on facade, front porch enclosed with brick in 1920s projecting slightly forward, plain double-hung windows with rough-faced stone sills/lintels, oval-glass doors. Summer kitchen/root cellar not modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 17.0 m, 211 m2, 11.6x18.5 m east of Vernal Ave at 189 S; similar 209 m2 house 21.6 m south rejected as neighbour. Score 23, identity held.
Anchor = footprint ring vertex-mean (-109.527966075, 40.444141275), never the NRHP
point [-109.52818790899994, 40.44405945300008]. Footprint 211.0 m2, dist 17.0 m,
score 23.0, sources ['OpenStreetMap'], name None.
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

Heights: eave 6.4 m, total 9.0 m. Eave 6.4/ridge 9.0 m two-story photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

offset T-plan rebuilt as two offset rectangles with separate hip roofs and projecting facades; rectangular west bay kept, brick-enclosed porch brought forward with triangular pediment gable, stone sills/lintels and oval-glass disc. Identity vs southern neighbour remains held. Regression/detail: multiple-hip silhouette now legible, openings regular.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 82004166 Curry, Lewis, House (uintah, Utah)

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
- Footprint fit: 2/5

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: Offset T-plan projecting facades, rectangular facade bay and brick-enclosed front porch with pediment are weak/absent; identity held vs similar southern house.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify 189 S Vernal Ave footprint vs 209 m2 southern neighbour.
- Offset long rectangles, multiple hip roofs, projecting bay, enclosed porch slightly forward.
- Plain double-hung windows with rough stone sills/lintels, oval-glass door suggestion; red brick.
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

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Offset T-plan projecting facades and regular windows now read, but rectangular facade bay and brick-enclosed front porch with pediment remain weak/absent; identity held vs similar southern house.
footprintProblem: unsure-match
Regression check: Stage 5 offset massing/window regularity improve, no regression; porch feature still missing.
