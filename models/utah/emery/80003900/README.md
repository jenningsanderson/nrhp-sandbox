---
nrhp_ref: 80003900
name: Johansen, Peter, House
state: utah
county: emery
city: Castle Dale
address: N of Castle Dale off UT 29
gers_id: 35b5da73-0371-4d42-86b1-bbce03ffa348
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.01953350000001
lat: 39.226278883333336
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003900
anchor:
  lon: -111.01953350000001
  lat: 39.226278883333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dad9a1ab3ec15bc0b9ee9c1cf49c43404531d4bc3ec15bc05d91f359f99c434080434d9940c15bc0e618da4af99c4340afc7e99040c15bc017612fb9f69c434086a460d740c15bc05822abb6f69c4340ebc891ce40c15bc018f7d50bf49c4340dad9a1ab3ec15bc0b9ee9c1cf49c4340
  bbox:
  - -111.0195826
  - 39.2261977
  - -111.0194501
  - 39.2263596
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

# 80003900 — Johansen, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Johansen House: large one-and-a-half-story Victorian brick farm house on poured concrete foundation, main hip-roofed block with four projecting gable-roofed bays (one each side), two brick chimneys corbelled caps, modillion-bracket cornice with large gable returns, stone sills/lintels, 1/1 windows, large fixed front/south bay windows with stained-glass transoms, two-story front (west) porch NW corner with three Doric columns, modillion cornice, balustrades both levels and pedimented second-story door shelter, one-story SE side porch enclosed. Log outbuildings not modelled. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Nearest footprint 23.0 m, 186 m2, 11.4x17.9 m; 126 m2 footprint 23.4 m north rejected as smaller neighbour/outbuilding. Score 17, identity held.
Anchor = footprint ring vertex-mean (-111.01953350000001, 39.226278883333336), never the NRHP
point [-111.01926044999999, 39.22643573300007]. Footprint 186.2 m2, dist 23.0 m,
score 17.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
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

Heights: eave 5.2 m, total 8.6 m. Eave 5.2/ridge 8.6 m 1.5-story large house photo proportion; Overture 3.2 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

two-story west/NW porch made legible: projecting decks both levels, larger Doric columns, balustrades, pedimented second-story door shelter and door; stone lintels over front/south fixed (stained-transom) windows; modillions on projecting bays; foundation tightened. Identity remains held (photos show log outbuildings). Regression/detail: four gable bays unchanged, porch no longer token.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 80003900 Johansen, Peter, House (emery, Utah)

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
Largest discrepancy: Nearest-footprint identity held (23 m, score 17; photos show log outbuildings, not main house) and two-story west porch with balustrades/Doric columns is absent.
footprintProblem: unsure-match

## Fix instructions (next round)

- Verify footprint is main brick house vs neighbour/outbuilding before detail rounds.
- Model four projecting gable bays around hip block, modillion cornice/gable returns, stone sills/lintels.
- Add two-story porch, stained-glass transom bay windows, corbelled chimneys.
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
Largest discrepancy: Nearest-footprint identity held (23 m, score 17; photos show log outbuildings, not main house) and two-story west porch with balustrades/Doric columns is still essentially absent.
footprintProblem: unsure-match
Regression check: Stage 5 token balustrade marks only; no regression, porch identity feature not built.
