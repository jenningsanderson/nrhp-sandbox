---
nrhp_ref: 1049362
name: Martin, Manfred and Ethel, House
state: utah
county: uintah
city: Vernal
address: 163 N. Vernal Ave.
gers_id: 88c5d696-2c2f-4551-9938-ef71685e8781
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -109.5290772
lat: 40.457741516666665
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001422
anchor:
  lon: -109.5290772
  lat: 40.457741516666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d2020f67d9615bc04d028a47983a4440bac0406bd9615bc0c9bbd9d59a3a4440941a35bade615bc028c412c59a3a4440c49ed1b1de615bc0c145ddbd923a4440fa2d9512dd615bc091c140c6923a4440e2ebc616dd615bc0e8c64f3e983a4440d2020f67d9615bc04d028a47983a4440
  bbox:
  - -109.5292192
  - 40.4576032
  - -109.5288942
  - 40.4578502
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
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

# 04001422 — Martin, Manfred and Ethel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Martin House (1912): one-and-a-half-story brick first floor / wood-shingle upper crosswing Shingle-style house on sandstone foundation; broad front (east) gable, side gables north and south with three-sided bays (north one-story, south two-story), single-story gabled rear wing (doctor office), full-width front porch under front gable on square supports over low brick plinths, round oculus windows with triangular tabs in gable ends, cornice returns, stringcourse between brick and shingle. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 7.0 m but 391 m2 / 27.5x27.3 m, oversize/merged trace for the house; model rooted in its eastern portion at documented house scale, identity held. 7-Eleven candidate south and 199 m2 house north rejected as neighbours.
Anchor = footprint ring vertex-mean (-109.5290772, 40.457741516666665), never the NRHP
point [-109.52883236699995, 40.457760789000076]. Footprint 391.4 m2, dist 7.0 m,
score 33.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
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

Heights: eave 5.4 m, total 8.8 m. Eave 5.4/ridge 8.8 m from steep 1.5-story photo proportion; Overture 4.1 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

brick-first/dark-shingle-upper two-tone made distinct (upper was light accent); north one-story and south two-story three-sided bays rebuilt as angled prisms; porch square supports on contrasting brick plinths; oculus tabs and cornice trim; foundation only under house+office wing, not merged trace. Identity held. Regression/detail: cross-gable massing unchanged, bay faces now flat/angled not rectangular shards.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 04001422 Martin, Manfred and Ethel, House (uintah, Utah)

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
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: 391 m2 merged/oversize trace with model in eastern portion; brick-first/shingle-upper two-tone and three-sided side bays not distinct.
footprintProblem: merged

## Fix instructions (next round)

- Rematch/subdivide trace to house plan; verify rear doctor-office wing extent.
- Brick lower + dark wood-shingle upper with stringcourse; broad east gable, north/south gables.
- Full-width porch on square supports/brick plinths, oculus windows with triangular tabs, cornice returns.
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

Re-judge scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: 391 m2 merged/oversize trace with model in eastern portion; brick-first/shingle-upper two-tone and three-sided side bays are not distinct, upper story merges with roof.
footprintProblem: merged
Regression check: Stage 5 porch/bay detail regular, no regression; materials two-tone still fails.
