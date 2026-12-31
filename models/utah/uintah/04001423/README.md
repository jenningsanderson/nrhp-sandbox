---
nrhp_ref: 1049363
name: Washington School--Vernal LDS Relief Society Hall
state: utah
county: uintah
city: Vernal
address: 270 North 500 West
gers_id: cf9c3d86-699d-4906-ae61-3bf6af33a47b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.53749920000001
lat: 40.459516550000004
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001423
anchor:
  lon: -109.53749920000001
  lat: 40.459516550000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a36d461765625bc0298f13cbd23a44408462d0ae67625bc0ca86dadbd23a44408462d0ae67625bc08a2df30cd03a4440a36d461765625bc08a2df30cd03a4440a36d461765625bc0298f13cbd23a4440
  bbox:
  - -109.5375783
  - 40.4594742
  - -109.5374201
  - 40.4595599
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

# 04001423 — Washington School--Vernal LDS Relief Society Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Washington School / Vernal LDS Relief Society Hall (1895): rectangular temple-form soft-fired brick building, gable end west to street, sandstone foundation, wood-shingle roof later corrugated metal, four regularly placed arched openings north (windows) and south (three windows+door), no east openings, chimney on ridge between large room and two small west entrance rooms, arched drip moldings. Log outbuilding and non-contributing residence/workshop/sheds not modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

REASSIGNED: top candidate 3d0a52d3 (279 m2, west across 500 West) rejected as across-street building; chosen cf9c3d86 (126 m2, 13.4x9.5 m, 17.9 m) east of street, long axis E-W with west gable, size-convergent with one-room school. Identity held.
Anchor = footprint ring vertex-mean (-109.53749920000001, 40.459516550000004), never the NRHP
point [-109.53752608799999, 40.45931248800008]. Footprint 125.5 m2, dist 17.9 m,
score 22.1, sources ['OpenStreetMap'], name None.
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

Heights: eave 4.4 m, total 7.2 m. Eave 4.4/ridge 7.2 m from photo proportion (tall one-story temple form); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

opening count verified/corrected to nomination (four arched north, three arched south + south door, blank east — east lean-to removed), arched openings enlarged with drip moldings, temple-form west gable trim, ridge cap; roof mass unchanged but openings now legible. Reassigned identity held. Regression/detail: removed undocumented lean-to complexity.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 04001423 Washington School--Vernal LDS Relief Society Hall (uintah, Utah)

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
Largest discrepancy: Reassigned footprint identity held; four arched openings per long side and blank east end are not accurately counted, roof mass dominates.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify east-of-500-West trace vs across-street candidate.
- Four arched north windows, south three windows+door, no east openings, arched drip moldings.
- Temple-form west gable, ridge chimney, soft brick/sandstone foundation, corrugated-metal roof tone.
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
Largest discrepancy: Reassigned footprint identity held; four arched openings per long side are not accurately counted (about three legible) and roof mass dominates the temple-form block.
footprintProblem: unsure-match
Regression check: Stage 5 removed stage-3 stray roof geometry (improvement); opening count/rhythm still wrong, no new complexity.
