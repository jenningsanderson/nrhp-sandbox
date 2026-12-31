---
nrhp_ref: 85000804
name: Castle Dale High School Shop
state: utah
county: emery
city: Castle Dale
address: 300 N. Center St.
gers_id: c33d260b-7121-4cc1-a46f-cd70673a33c9
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.02134817999999
lat: 39.21590222
eave_height_m: 4.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000804
anchor:
  lon: -111.02134817999999
  lat: 39.21590222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a59993bc5fc15bc0de7536e49f9b4340407562c55fc15bc0d9aac9f89c9b434083cc84155dc15bc039b302e89c9b4340e8f0b50c5dc15bc01f65c405a09b43401e21b9eb5bc15bc0ba298afc9f9b4340956bc0d65bc15bc080b0f8f2a79b4340a0cb8a975dc15bc021a8bf03a89b4340a0cb8a975dc15bc0c85cbe9aa89b43406a566c825ec15bc098d821a3a89b4340f30b65975ec15bc0793afcda9f9b4340a59993bc5fc15bc0de7536e49f9b4340
  bbox:
  - -111.0214704
  - 39.2157259
  - -111.0212304
  - 39.2160839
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

# 85000804 — Castle Dale High School Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Castle Dale High School Shop: one-story brick PWA Moderne building, low-pitched parapeted gable roof, large low-relief pilasters with abstract torch-like decorative capitals breaking side walls into vertical window panels, 1965 concrete-block shed addition on one end. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

REASSIGNED: top candidate 6f897fc3 (44 m2, 7.1 m) rejected as shed/outbuilding, far too small for school shop; chosen c33d260b (533 m2, 20.7x39.6 m, 33.4 m south) size/form convergent with long shop building in photo. Identity held.
Anchor = footprint ring vertex-mean (-111.02134817999999, 39.21590222), never the NRHP
point [-111.02099527899998, 39.216253049000045]. Footprint 532.7 m2, dist 33.4 m,
score 6.6, sources ['Esri Community Maps'], name None.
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

Heights: eave 4.6 m, total 6.0 m. Eave/parapet 4.6/ridge 6.0 m one-story shop photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

parapet flattened/raised with low gable inset behind it (no longer reads as hip); pilasters repeated at ~5.8 m bay spacing with larger abstract torch capitals; tall multi-pane vertical window panels with mullions between pilasters; concrete-block addition openings/material contrast. Reassigned trace identity held. Regression/detail: PWA Moderne bay rhythm now legible.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 85000804 Castle Dale High School Shop (emery, Utah)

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
Largest discrepancy: Reassigned 533 m2 trace unverified; PWA Moderne pilasters with torch-like capitals and vertical window panels are token, parapeted gable reads as hip.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify chosen long building vs top candidate/shed and 1965 block addition extent.
- Flatten parapet, low-pitch gable behind it; repeat pilasters at photo bay spacing with abstract capitals.
- Large multi-pane window panels between pilasters; brick vs concrete-block addition contrast.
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
Largest discrepancy: Reassigned 533 m2 trace unverified; PWA Moderne pilasters with torch-like capitals and vertical window panels remain token under a parapet band.
footprintProblem: unsure-match
Regression check: Stage 5 parapet band improves roof read; lattice-like parapet detail is complexity without clear evidence — minor regression.
