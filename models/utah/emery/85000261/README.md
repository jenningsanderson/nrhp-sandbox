---
nrhp_ref: 85000261
name: Huntington Tithing Granary
state: utah
county: emery
city: Huntington
address: 65 W. 300 North
gers_id: 8f424ef4-7310-4383-a06e-1408aed83d03
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.9657513
lat: 39.331480925
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000261
anchor:
  lon: -110.9657513
  lat: 39.331480925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000054313ac5cfbd5bc0d5c7e8256baa43409197daf7cdbd5bc06a87bf266baa43409197daf7cdbd5bc0d2f7bfc870aa434054313ac5cfbd5bc0d2f7bfc870aa434054313ac5cfbd5bc0d5c7e8256baa4340
  bbox:
  - -110.9658063
  - 39.3313949
  - -110.9656963
  - 39.3315669
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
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

# 85000261 — Huntington Tithing Granary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Huntington Tithing Granary (1902-06): one-and-a-half-story frame rectangular gable-roof granary, balloon frame with interior horizontal siding crib, drop siding exterior (rough planks rear), door centered on east end below small window with pedimental head, shed extension removed leaving exposed frame on south wall. Tithing office/barn/cellar not modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 12.0 m, 180 m2, 9.5x19.0 m; near-identical 161 m2 footprint 16.2 m west rejected as neighbour barn. Score 28, identity held; footprint long axis N-S conflicts documented east-end door, door placed east side and flagged.
Anchor = footprint ring vertex-mean (-110.9657513, 39.331480925), never the NRHP
point [-110.96591502099994, 39.33141053200006]. Footprint 180.0 m2, dist 12.0 m,
score 28.0, sources ['Esri Community Maps'], name None.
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

Heights: eave 3.8 m, total 6.4 m. Eave 3.8/ridge 6.4 m 1.5-story granary photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

rebuilt at documented granary proportion centred in the over-long trace (length 18.4→12.4 m) with door centred in the gable end below small loft window and pedimental head — no longer forced onto the long side; exposed balloon-frame studs on shed-removed side. Orientation/identity vs western barn remains held (trace long axis conflicts documented east end). Regression/detail: form now reads as granary in photo.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 85000261 Huntington Tithing Granary (emery, Utah)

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
Largest discrepancy: Footprint long axis N-S conflicts documented east-end door; 180 m2 9.5x19 m trace is long for granary and east door/small pedimental window not legible.
footprintProblem: unsure-match

## Fix instructions (next round)

- Resolve orientation/identity vs near-identical western barn; do not force door onto long side.
- Model gable-end door centered below small pedimental window, exposed frame where south shed removed.
- Weathered drop siding/rough rear planks; check length against photo proportion.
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

Re-judge scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Footprint long axis N-S conflicts with documented east-end door orientation and the 180 m2 9.5x19 m trace is long for the granary, though door/small gable window are now legible.
footprintProblem: unsure-match
Regression check: Stage 5 east door/window improve legibility; vertical south-wall strips risk reading as invented openings — flag, minor regression risk.
