---
nrhp_ref: 79002493
name: Seeley, Justis Wellington II, House
state: utah
county: emery
city: Castle Dale
address: Center and 100 South Sts.
gers_id: 363236bf-b4f7-41d9-ab59-129ded74cfe7
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.01929955000001
lat: 39.2111044
eave_height_m: 4.9
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002493
anchor:
  lon: -111.01929955000001
  lat: 39.2111044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004d2b2a873bc15bc060fd440a0a9b4340458df8043fc15bc0389e74c7079b4340572c34c63dc15bc046e80c31039b4340413855ad3bc15bc0a4bcfb88049b43406528dd4c3bc15bc046e80c31039b434036d88aec39c15bc03ff78a13049b43404d2b2a873bc15bc060fd440a0a9b4340
  bbox:
  - -111.0194714
  - 39.2110349
  - -111.0191604
  - 39.2112439
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 4.0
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

# 79002493 — Seeley, Justis Wellington II, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Seeley House (1889): one-and-a-half-story red brick (adobe faced with brick) T-plan house, three-opening facade south, very plain wood trim/cornice, composition shingle roof (orig. wood), shed-roofed wing at right rear, tall brick chimneys. Exterior unaltered except roof. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 22.3 m but 374 m2 rotated trace, oversize for the house (merged/ML); model at documented house scale centred in trace, identity held. Smaller candidates 31.8-34.8 m rejected as neighbours/outbuildings.
Anchor = footprint ring vertex-mean (-111.01929955000001, 39.2111044), never the NRHP
point [-111.01896679799995, 39.21111717200006]. Footprint 373.6 m2, dist 22.3 m,
score 17.7, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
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

Heights: eave 4.9 m, total 8.0 m. Eave 4.9/ridge 8.0 m 1.5-story photo proportion; Overture 3.4 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

removed merged-trace foundation slab (foundation now only under the documented T-plan), enlarged the three south openings with plain lintels at correct spacing, lowered shed rear wing, capped tall chimneys. Merged/oversize footprint identity remains held — model stays at documented house scale, not stretched to trace. Regression/detail: complexity reduced, facade rhythm regular.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 79002493 Seeley, Justis Wellington II, House (emery, Utah)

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
Largest discrepancy: 374 m2 rotated merged/ML footprint is oversize for the 1.5-story T-plan house; model centred in trace does not fit footprint, and three-opening south facade is sparse.
footprintProblem: merged

## Fix instructions (next round)

- Rematch or subdivide trace to documented house plan; anchor to verified house outline, not merged trace.
- Add three south openings at correct spacing, plain trim/cornice, shed rear wing and tall chimneys.
- Keep red brick; differentiate composition-shingle roof.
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

Re-judge scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: 374 m2 rotated merged/ML footprint is oversize for the 1.5-story T-plan house; model centred in trace does not fit footprint and three-opening south facade is sparse.
footprintProblem: merged
Regression check: Stage 5 foundation/trim only; no regression, but no opening/bay improvement over stage 3.
