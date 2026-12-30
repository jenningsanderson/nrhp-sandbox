---
nrhp_ref: '100000914'
name: Crump--Howard House
state: montana
county: Lewis and Clark
city: Helena
address: 1003 9th Ave.
gers_id: eb24164b-a8c8-4986-bd85-9788a297a4e4
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/100000914/JUDGE.md
lon: -112.02362487142857
lat: 46.588541414285714
eave_height_m: 5.49
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000914.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000914.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000914
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/100000914/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.02362487142857
  lat: 46.588541414285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000003a99130f83015cc015713ac9564b47401045dcf783015cc003345bc3564b4740f8eb04ea83015cc09a33ec41524b47408867093282015cc029eed34c524b47407641333e82015cc0047c1233564b474046bafa0c83015cc01bbee02e564b47403a99130f83015cc015713ac9564b4740
  bbox:
  - -112.0236797
  - 46.5884478
  - -112.0235715
  - 46.588586
  index_anchor_offset_m: 3.66
---

# Crump--Howard House — NRHP 100000914 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `eb24164b-a8c8-4986-bd85-9788a297a4e4`
- Anchor (sculpt origin): lon -112.02362487142857, lat 46.588541414285714 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
  (footprint source: cache:overture-montana.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 4.5 m, total 7.5 m. TEXT-ONLY. Eave 4.5m/ridge 7.5m inferred (ML height 5.49m mean-like); colour inferred, text gives materials only.
- Materials: Cream board siding (inferred colour), patterned-shingle band/roof dark, stone foundation, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000914.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000914.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000914

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "main house is a 1.5 story wood-frame north-south oriented Queen Anne building constructed on a stone foundation"
> "steeply-pitched hipped roof with lower cross gables (with a dominant, decorated front-facing gable)"
> "widow's walk is located on the northwest corner of the house, above the original front porch (now enclosed)"
> "single-story original front-porch component has a clipped northeast corner"
> "small fixed hexagonal window is located west of the entrance in the north wall"
> "one-story hipped-roof addition extends off the south side of the house"

## Improvements by stage

Stage 1 hip main + porch component + south addition + cross/front gables. Stage 2 hex window, paired windows, French doors, wall fenestration. Stage 3 foundation/shingle bands, pent roof, widow's-walk railing, stickwork, chimney.

## Gaps / labelled inference

- TEXT-ONLY: colours/proportions inferred from Section 7.
- Clipped NE porch corner approximated square; rear house/garage (2nd contributing) not in footprint, excluded.
- Spindlework/flared walls non-extant per text, omitted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Widow's walk built over the enclosed front porch (deck, full-perimeter posts/rails); decorated front gable with stickwork grid, medallion, pronounced pent-roof break and paired window breaking it; patterned-shingle band widened with course lines, stone foundation bands, chimney recoloured from dark blue to wall/trim. Text-only label remains. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Rejudge note (widow's-walk/stickwork/pent-roof fragmentary) addressed:
widow's walk over enclosed front porch raised/thickened with full-perimeter
accent posts and double trim rails plus deck edge; clipped NE porch corner
panel (evidence); front gable bargeboards, thick accent stickwork grid,
enlarged medallion, deeper pent roof on brackets; hexagonal window and entry
enlarged; patterned-shingle diamonds, accent stone foundation with joint
strips, east cross-gable stickwork, south-addition separation band.
Text-only label remains. `candidate.gltf` is now stage 6; `iteration-6.png`
rendered. No index edit.

## Round 7 improvement (sculptor, not judge — 2026-12-29)

Judge round-6 largest discrepancy (widow's walk/stickwork scaffold-like
and merging with roof, long side walls blank, patterned-shingle band a
dark stripe, stone foundation navy) addressed: long east+west walls
fenestrated on both floors (regular rhythm, labelled inference —
TEXT-ONLY remains) with corner boards, water table and eave fascia;
patterned-shingle band reworked narrower on a wall-tone ground with
trim courses and roof-material diamonds (no solid dark stripe); stone
foundation rebuilt in stone grey (stage-7 accent; glass overlays use
roof material) with trim joints on all sides including porch/addition;
widow's walk rebuilt as a solid deck with trim balustrade (top/mid
rails, balusters, corner newels) over the enclosed front porch; front
gable stickwork re-done in trim with medallion, paired window and pent
roof; hexagonal window and entry re-glazed dark; cross-gable eave
boards and south-addition fenestration/French doors/separation band.
Footprint (8.3x15.3 m, north front component west 4.2 m) already
matches the model decomposition; clipped NE porch corner and excluded
rear house/garage remain labelled gaps. `candidate.gltf` is now stage 7
(7,344 tris; bounds x -4.5..4.4, h 0.0..8.2, z -5.3..10.6);
`iteration-7.png` rendered. No JUDGE.md or index.yaml edit; not
self-judged.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest discrepancy (widow's walk/stickwork scaffold-like clutter merging with the dominant hip/cross-gable roof; south addition reads flat-roofed slab) addressed: widow's walk simplified to a panelled balustrade parapet (solid wall panels, stone cap, panel divisions) over the enclosed front porch; front gable reskinned clean with three thick sticks, two rails, medallion, paired window and bargeboards proud of earlier stickwork, pent-roof fascia; roof lightened weathered with trim ridge/hip caps and shingle courses on east/west slopes; south addition rebuilt as a hipped volume with ridge/hip caps, roof courses, fascia and sash-cross French doors/windows; side windows re-glazed sash-cross. TEXT-ONLY label remains. `iteration-8.png` two-panel standard+opposite/principal. `candidate.gltf` = stage 8 (8,151 tris, 1,182,789 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# 100000914 Crump--Howard House — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (8.6x15.7m bbox, h8.1m; 672 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 3.0 | 3.40 | **FAIL** |

Text-only, judged against Section 7. 1.5-story Queen Anne mass, steep hipped roof with cross gables, pent-roof band, enclosed front porch, hexagonal window and south addition are present. Identity detail is thin: widow's walk over the former porch, front-gable stickwork, patterned-shingle/wood-shingle texture separation and stone foundation are weak or absent; chimney reads dark blue.

**Largest fix:** Build the widow's walk over the enclosed front porch and the decorated front gable (stickwork + pent-roof break with paired window), with shingle-texture separation.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.0 / 3.5 / 3.5 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Shingle band/chimney improved, but widow's-walk/stickwork/pent-roof front fix only fragmentary/behind roof in view; text-only.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

- Judge: independent subagent, blind to prior JUDGE.md entries for this ID (not read); scored from iteration-6.png, an opposite-azimuth judge render of candidate.gltf, README evidence/gaps, and candidate bounds/materials. No sculpt.py, candidate, or index.yaml edit by judge.
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.0, footprintFit 3.5, mean 3.3
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: HELD
- Largest discrepancy: Widow's walk/stickwork/hex window are now legible from opposite azimuth but scaffold-like and merge with the dominant hip/cross-gable roof; long side walls largely blank, patterned-shingle band reads as a dark stripe, stone foundation renders navy.
- Impossible / missing evidence: TEXT-ONLY: colour/proportions inferred, clipped NE porch corner approximated square, rear house/garage excluded. No footprint impossibility (verified anchor); failure is mean, not footprint.

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.5, openingsBays 3.5, features 3.0, materials 3.0, footprintFit 3.5, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Side walls fenestrated and foundation now stone grey, hex window/entry legible opposite, but widow's walk/stickwork still scaffold-like clutter merging with dominant hip/cross-gable roof; south addition reads flat-roofed slab.
- Impossible / missing evidence: TEXT-ONLY colours/proportions inferred, clipped NE porch approximated, rear house/garage excluded. No footprint impossibility; failure is mean.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `5d49d194ce93b30e7547c8eb42aca293b9c353b59abda23c3201b6d96b939803`
- Scores: massingRoof 3.5, openingsBays 3.5, features 3.0, materials 3.0, footprintFit 3.5, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: South addition now reads hipped rather than flat slab and side fenestration/foundation/hex window are present, but widow's walk + decorated front gable still read as scaffold-like clutter merging with the dominant hip/cross-gable roof in the opposite panel; stickwork/medallion not clean at scale.
- Impossible / missing evidence: TEXT-ONLY colours/proportions inferred, clipped NE porch approximated, rear house/garage excluded. No footprint impossibility; failure is mean.
