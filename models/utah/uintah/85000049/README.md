---
nrhp_ref: 85000049
name: St. Paul's Episcopal Church and Lodge
state: utah
county: uintah
city: Vernal
address: 226 W. Main St.
gers_id: e8c6ef31-f00c-44e0-8eb4-83888db3e941
overture_version: 1
status: held
lon: -109.533039175
lat: 40.45593295
eave_height_m: 5.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000049
anchor:
  lon: -109.533039175
  lat: 40.45593295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006f8445451c625bc0464c3f975f3a444079573d601e625bc0464c3f975f3a444079573d601e625bc068976f7d583a44403fe99f3b1c625bc079a63c5f583a44406f8445451c625bc0464c3f975f3a4440
  bbox:
  - -109.533104
  - 40.4558219
  - -109.5329732
  - 40.4560422
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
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

# 85000049 — St. Paul's Episcopal Church and Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

St. Paul's Episcopal Church (1901) and Lodge: church is rectangular Gothic Revival, steeply pitched gable roof, brick walls, sandstone sills/foundation/water table, large pointed-arch stained-glass window centered in south gable facing Main St flanked by two brick buttresses, five buttresses along each side, rear wall wood-shingle siding, small concrete-block rear addition. Two-story brick Craftsman Lodge next door is a separate contributing building, NOT modelled (flagged complex). Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Score 38.4, 1.6 m, 265 m2, 11.1x24.4 m long N-S church; 359 m2 footprint west rejected as Lodge/neighbour. Church only modelled.
Anchor = footprint ring vertex-mean (-109.533039175, 40.45593295), never the NRHP
point [-109.53311808999996, 40.45592344100004]. Footprint 265.2 m2, dist 1.6 m,
score 38.4, sources ['OpenStreetMap'], name None.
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

Heights: eave 5.6 m, total 11.0 m. Eave 5.6/ridge 11.0 m steep Gothic photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

south pointed-arch stained-glass window centred and enlarged (2.4→3.05 m, to 7.65 m) flanked by stepped front buttresses; five stepped buttresses per side with enlarged arched windows between; rear shingle gable band and concrete-block addition distinguished. Lodge still omitted. Regression/detail: buttress rhythm regular, no token piers.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 85000049 St. Paul's Episcopal Church and Lodge (uintah, Utah)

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
- Footprint fit: 4/5

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Large pointed-arch stained-glass south window is small/misplaced and five side buttresses are token; rear shingle wall/block addition unclear.
footprintProblem: none

## Fix instructions (next round)

- Center/enlarge south gable pointed window flanked by two buttresses.
- Five buttresses each side with arched windows between, sandstone sills/water table/foundation.
- Rear wood-shingle gable + small block addition; note Lodge omitted.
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

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Large pointed-arch stained-glass south window is present but distorted/small and side buttresses remain token; rear shingle wall/block addition unclear.
footprintProblem: none
Regression check: Stage 5 buttress/window detail improves legibility, no regression; window shape still distorted.
