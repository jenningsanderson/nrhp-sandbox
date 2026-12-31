---
nrhp_ref: 80003903
name: Emery LDS Church
state: utah
county: emery
city: Emery
address: Off UT 10
gers_id: dbb79fcc-9c39-4c45-88d3-9a74802647da
overture_version: 5
status: held
lon: -111.247324875
lat: 38.92426435
eave_height_m: 5.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003903
anchor:
  lon: -111.247324875
  lat: 38.92426435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000002a0b15d2cf5bc09049eb14507643407bf42b42d6cf5bc09049eb145076434045549742d6cf5bc044d2b8814c764340002a0b15d2cf5bc044d2b8814c764340002a0b15d2cf5bc09049eb1450764340
  bbox:
  - -111.2474524
  - 38.9242098
  - -111.2471974
  - 38.9243189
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

# 80003903 — Emery LDS Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Emery LDS Church: wood-frame clapboard structure lined with adobe brick on stone foundation, main facade east with tower and belfry covered with Mansard roof and metal/wood railing, secondary gables north and south with shingle siding, small bishop's office projecting west, dimensions 36'5" x 84 ft, tall narrow windows. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Score 40.0 with margin, 0.0 m, 266 m2, 22.1x12.1 m vs nomination 11.1x25.6 m (284 m2); convergent.
Anchor = footprint ring vertex-mean (-111.247324875, 38.92426435), never the NRHP
point [-111.24736167799995, 38.92420978800004]. Footprint 266.3 m2, dist 0.0 m,
score 40.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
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

Heights: eave 5.2 m, total 13.2 m. Eave 5.2/ridge 8.4/tower 13.2 m photo proportion; Overture 4.0 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

tower raised/narrowed (shaft to 10.2 m, Mansard + belfry to 14.4 m) with railing and arched belfry openings on three faces, tall tower window; five regular tall narrow side windows per side; shingle-sided secondary N/S gable projections and bishop's-office window. Regression/detail: tower now rises well above ridge as in photo.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 80003903 Emery LDS Church (emery, Utah)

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
- Materials/color: 4/5
- Footprint fit: 4/5

Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: East tower/belfry is too squat: Mansard cap and railing barely rise above main ridge versus tall narrow tower in photo; tall narrow side windows sparse.
footprintProblem: none

## Fix instructions (next round)

- Raise/narrow tower, distinct Mansard belfry with arched openings and railing.
- Add secondary north/south gables with shingle siding, bishop’s office west projection.
- Regular tall narrow windows; white clapboard + stone foundation.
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
Largest discrepancy: Tower/belfry now rises above ridge with railing, but tall narrow side windows remain sparse (about two legible) vs the documented regular rhythm.
footprintProblem: none
Regression check: Stage 5 tower heightening is a clear improvement, no regression; openings still below bar.
