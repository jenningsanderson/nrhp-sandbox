---
nrhp_ref: 78002658
name: Ferron Presbyterian Church and Cottage
state: utah
county: emery
city: Ferron
address: Mill Rd. and 3rd West
gers_id: a36eba0a-a111-450a-898c-d83a9b9a7eb2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.13909071111111
lat: 39.09278340555555
eave_height_m: 6.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002658.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002658.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002658
anchor:
  lon: -111.13909071111111
  lat: 39.09278340555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000ee43392ce8c85bc05d9fde31e18b4340d6468666e8c85bc0c8df0731e18b4340b9e8bf62e8c85bc09ad76c40df8b43401279dc01e8c85bc0e141b3ebde8b43404e1e60f7e7c85bc04e469561dc8b434078a3456ce6c85bc0c5beae70dc8b4340cca1a06fe6c85bc0d0dcf934dd8b4340d7f09991e6c85bc0a75d4c33dd8b4340e92d7997e6c85bc06a6d7594de8b4340b4ef4053e5c85bc0b866e1a1de8b434043aa285ee5c85bc05167ee21e18b4340a298bc01e6c85bc0ab6a381be18b4340b4d59b07e6c85bc068757286e28b43407242322ee6c85bc0b069ef9de28b43400702092fe6c85bc03eae0d15e38b4340d707a3a3e6c85bc0806f8912e38b43403727e5a4e6c85bc0386167afe38b4340a161d630e8c85bc09164b1a8e38b4340ee43392ce8c85bc05d9fde31e18b4340
  bbox:
  - -111.1391846
  - 39.092663
  - -111.1389969
  - 39.0928859
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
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

# 78002658 — Ferron Presbyterian Church and Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Ferron Presbyterian Church (1908-11) and Cottage: Late Gothic Revival locally quarried stone and brick, two stories with half first story below ground, T-shape plan bottom of T east, bell tower at southeastern intersection with crenellations and arched belfry openings, wood-shingle gable roofs with gingerbread gable ornament, large arched window east gable. Cottage/manse (two-story, brick first/frame shingle second, hip roof) is separate contributing building, NOT modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

REASSIGNED by name/form: candidate named Old Presbyterian Church, 280 m2, 16.2x24.6 m T-plan trace, 291.5 m from NRHP point (point/address Mill Rd & 3rd West appears mislocated); nearest unnamed houses rejected. Identity held pending field verify.
Anchor = footprint ring vertex-mean (-111.13909071111111, 39.09278340555555), never the NRHP
point [-111.14179743699998, 39.09316744300003]. Footprint 280.3 m2, dist 291.5 m,
score 17.2, sources ['OpenStreetMap'], name Old Presbyterian Church.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 6.0 m, total 10.8 m. Eave 6.0/ridge 9.6/tower 10.8 m from photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

bell tower raised (9.2→11.0 m) and narrowed with taller arched belfry openings, mid-tower arch and full crenellation ring; great east arched window enlarged (2.2→2.85 m wide, to 7.5 m) with gable roundel; gingerbread eave brackets. Cottage still omitted; reassigned footprint identity remains held. Regression/detail: tower silhouette now reads against ridge as in photo, no invented openings elsewhere.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 78002658 Ferron Presbyterian Church and Cottage (emery, Utah)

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
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Reassigned named footprint 291.5 m from NRHP point remains unverified; crenellated bell tower is squat and large arched east-gable window is not legible.
footprintProblem: unsure-match

## Fix instructions (next round)

- Field/address-verify Old Presbyterian Church trace; keep held until confirmed.
- Raise/narrow tower at SE intersection of T, arched belfry openings + crenellations at photo proportion.
- Enlarge pointed/arched east window, gingerbread gable ornament; note cottage omitted.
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

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Reassigned named footprint 291.5 m from NRHP point remains unverified; large arched east-gable window is token/distorted despite taller crenellated tower.
footprintProblem: unsure-match
Regression check: Stage 5 tower heightening improves silhouette, no added irregular complexity; arched openings remain distorted triangles in render.
