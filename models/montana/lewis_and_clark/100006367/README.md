---
nrhp_ref: '100006367'
name: F.M. Mack General Store
state: montana
county: Lewis and Clark
city: Augusta
address: 210 Main St.
gers_id: d8fb204a-ac16-43aa-a02f-2e78441ed19c
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/100006367/JUDGE.md
lon: -112.39260122222223
lat: 47.49233246666667
eave_height_m: 5.36
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006367
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/100006367/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.39260122222223
  lat: 47.49233246666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000006d301eef1f195cc0acb3b51902bf47404f31186d1f195cc09feb562a03bf47402054f3661e195cc07c5d2b4602bf47407ab9991b1d195cc0b68311fb04bf4740ef0b9ef820195cc061d56a5908bf4740ddb419a721195cc0794b83ec06bf4740ddb17d6d22195cc0d234289a07bf47407d02cd8c23195cc08c60884105bf47406d301eef1f195cc0acb3b51902bf4740
  bbox:
  - -112.3927948
  - 47.4922516
  - -112.3924016
  - 47.4924423
  index_anchor_offset_m: 1.26
---

# F.M. Mack General Store — NRHP 100006367 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `d8fb204a-ac16-43aa-a02f-2e78441ed19c`
- Anchor (sculpt origin): lon -112.39260122222223, lat 47.49233246666667 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 5.36 m, total 6.4 m. Parapet 6.4m by photo proportion; Overture 5.36m treated as side eave, manifest total 8.56m rejected.
- Materials: White clapboard, grey shed roofs, dark storefront glass, pale sign band/cornice/bulkheads.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006367.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006367.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006367

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "a frame building with paired bracketed cornice"
> "white clapboard false-front store, tall sign band, upper clerestory band of small panes"
> "ground storefront 4+4 large panes flanking recessed central double door with sidelight/transom, panelled bulkheads"
> "side walls stepping/sloping down to a lower rear (NW) wing with shed roof, brick chimney on rear wing"

## Improvements by stage

Stage 1 false-front block, stepped sides, rear wing. Stage 2 sign band, clerestory, storefront, bulkheads, side openings, chimney. Stage 3 cornice cap, paired brackets, blade sign.

## Gaps / labelled inference

- NPS Text/Photos PDFs not digitized — sculpted from Historic Montana text + photographs, labelled.
- Sign lettering not modeled (blank band/blade). Rear wing form from historic photo only.
- Merged-blob footprint: main block rooted on SE front edge, blob corners left empty.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

SKIPPED (footprint-held, document only): footprintFit 2.5, merged-blob footprint, parapet/false-front + bracketed cornice unresolved within the blob. No sculpt.py/candidate/render change in round 5; needs footprint separation/rematch decision before any further sculpting.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Judge largest fix implemented (not skipped): parapet/false-front rebuilt as
six seated panels with parapet back/coping mass; broad wedge shed replaced by
seven segmented low-slope roof strips behind the parapet (front edge 5.95 m <
parapet 6.4 m); deep cornice cap on a frieze/back plate with nine protruding
paired accent brackets seated on the facade; sign band bordered, clerestory
and 4+4 storefront re-framed, panelled bulkheads, corner pilasters, storefront
head band; main/rear-wing separation via junction notch band, wing trim band,
segmented rear-wing roof and enlarged chimney; stepped side-wall caps.
Merged-blob footprint itself unchanged (rematch still coordinator's call).
`candidate.gltf` is now stage 6; `iteration-6.png` rendered. No index edit.

## Round 7 improvement (sculptor, not judge — 2026-12-29)

Judge round-6 largest discrepancy (false-front does not dominate, shed
roof overwhelms, brackets black fragments, clerestory/storefront barely
legible, rear wing blank, merged-blob footprint) addressed by a stage-7
REBUILD on footprint DECOMPOSITION. The footprint polygon in frame uv
is an orthogonal stepped L, not a blob: front strip u -4.25..6.65 x
v 0.42..6.01, mid block u -8.60..6.60 x v 6.01..21.49, rear strip
u -8.67..0.80 x v 21.49..25.73. Decomposition (labelled inference):
main store = u -4.25..6.65, v 0.42..21.49 with parapet false front and
low segmented flat roof behind it; lower west/rear wing =
u -8.67..-4.25, v 6.01..25.73 plus rear strip. Rematch attempt:
review queue lists a single candidate (score 100, runner-up 53.9,
Microsoft ML Buildings only) — there is no runner-up footprint to
rematch to, so the polygon itself is decomposed rather than a match
being falsified. False front rebuilt tall/dominant with seated panels,
coping, frieze and nine PAIRED CREAM brackets (no black fragments),
corner pilasters; sign band bordered (lettering still blank, not
fabricated), clerestory and 4+4 storefront panes framed in dark glass,
panelled bulkheads, RECESSED central double door with vestibule cheeks
and step; side/rear/notch fenestration and rear door so the wing is no
longer blank; rear-wing brick chimney (stage-7 accent = brick).
`candidate.gltf` is now stage 7 (2,800 tris; bounds x -14.7..16.3,
h 0.0..6.5, z -12.4..9.3); `iteration-7.png` rendered. No JUDGE.md or
index.yaml edit; not self-judged. NPS PDFs remain not digitized.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest discrepancy (huge flat grey roof plane overwhelms the low false front, side walls largely blank paneling, sign band blank) addressed: main and wing roofs re-clad as pale segmented deck panels with accent seams/standing seams over the grey plane (glass keeps the roof material, so no material swap); false front strengthened with deeper cornice cap, enlarged paired brackets and parapet panel divisions; sign band given raised panels and rules (lettering still not fabricated; NPS PDFs remain not digitized); side/rear walls given clapboard courses, sash-cross windows with lintels and corner boards. Footprint decomposition remains labelled inference. `iteration-8.png` two-panel standard+opposite/principal. `candidate.gltf` = stage 8 (4,842 tris, 706,458 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# 100006367 F.M. Mack General Store — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (23.1x19.3m bbox, h6.4m; 538 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 3.0 | 2.5 | 3.0 | 3.0 | 2.80 | **FAIL** |

Storefront glazing, entry and paired-bracket cornice intent are present; nomination PDFs are not digitized so evidence is thin. Footprint is a merged blob and the model fills it with a broad hipped/wedge roof: the frame store's parapet/false-front reading and bracketed cornice do not resolve, cornice brackets float, and rear-wing separation is unclear.

**Largest fix:** Resolve the front as a parapet/false-front with the paired bracketed cornice seated on the facade and a low/flat roof behind it, separating main store from rear wing within the merged footprint.

## Round 6 independent blind re-judge (2026-12-29)

- Judge: independent subagent, blind to prior JUDGE.md entries for this ID (not read); scored from iteration-6.png, an opposite-azimuth judge render of candidate.gltf, README evidence/gaps, and candidate bounds/materials. No sculpt.py, candidate, or index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.0, materials 3.5, footprintFit 2.5, mean 3.0
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: HELD
- Largest discrepancy: False-front/parapet still does not dominate: segmented shed roof overwhelms the facade in iteration-6, paired brackets read as black fragments, clerestory/storefront X-glazing and recessed central door are barely legible; rear wing blank from opposite azimuth.
- Impossible / missing evidence: Merged-blob footprint (main block rooted on SE front edge, blob corners empty; candidate bounds 22.81x19.30 m) cannot be separated inside sculpting; NPS Text/Photos not digitized, sign lettering blank, rear-wing form historic-photo only. Needs footprint separation/rematch, not more ornament.

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.0, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 3.0, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: False front/brackets/clerestory/4+4 storefront/recessed door now legible and rear wing fenestrated, but huge flat grey roof plane overwhelms the low false front, side walls remain largely blank paneling, sign band blank.
- Impossible / missing evidence: L-footprint decomposition is labelled inference (single candidate, no runner-up); NPS PDFs not digitized, sign lettering blank. Not impossible; mean/massing below bar.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `d7d1a0d7f73e3e099090be98932ba1b4197b6799bb3f0001acb4b0072cfd43b4`
- Scores: massingRoof 3.0, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 3.0, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: False front, paired brackets, clerestory, 4+4 storefront and recessed central door are legible and rear wing is fenestrated, but the huge pale segmented flat roof still overwhelms the low false front in both panels and side walls remain largely blank paneling; sign band blank (lettering correctly not fabricated).
- Impossible / missing evidence: L-footprint decomposition is labelled inference (single candidate, no runner-up); NPS PDFs not digitized. Not impossible; mean/massing below bar.
