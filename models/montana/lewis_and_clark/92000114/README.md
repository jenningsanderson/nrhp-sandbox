---
nrhp_ref: '92000114'
name: Silver King Ranch
state: montana
county: Lewis and Clark
city: Lincoln
address: Roughly 15 mi. NE of Lincoln in Helena NF
gers_id: 344f360a-190b-407f-a11d-aeb76b97be41
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/92000114/JUDGE.md
lon: -112.5610864
lat: 47.0718372
eave_height_m: 3.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000114
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/92000114/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.56109408
  lat: 47.07184976
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000299e6978e9235cc0b6c99706348947400b54104dea235cc076148cef30894740891f0835e8235cc09419cae42f89474072c9cc60e7235cc0d4ced5fb32894740299e6978e9235cc0b6c9970634894740
  bbox:
  - -112.5611756
  - 47.0717741
  - -112.5609972
  - 47.0719002
  index_anchor_offset_m: 1.51
---

# 92000114 Silver King Ranch — sculpting candidate (rebuild from scratch, tranche A)

Roughly 15 mi. NE of Lincoln in Helena NF, Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/92000114.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 692 triangles, 107482 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/92000114.pdf` / `.cache-nrhp-photos/92000114.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "Measuring 61'9" long x 31'8" wide, this two story log building is constructed of peeled, square-notched logs, trimmed with cornerboards"
- "It is square in massing with a projecting rear wing, and a steeply-pitched hipped roof capped by a small gable"
- "A central chimney rises above the roof's gable peak"
- "On the east elevation, an open shed porch supported on log posts spans the first story"
- "Two doors enter from this side, and are set to either end of the wall. Between them, a pair of windows, double-hung, 1-over-1 is set just off center"
- "Above this a shed-roofed balcony originally projected, this was later enclosed as a small sitting room"
- "On the west elevation, a single story gabled wing projects"
- "Fifteen contributing historic buildings, sites and structures comprise this complex"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000114.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000114.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000114
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `344f360a-190b-407f-a11d-aeb76b97be41`, confidence low, provisional True.
- Sculpt origin (anchor): lon -112.56109408, lat 47.07184976
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=False, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-6.18, 7.35],
  y[-8.36, 5.58]; ring embedded in `sculpt.py`.
- Footprint mismatch: Major/partial: ML footprint ~11.1 x 10.3 m covers main block + porch only; text total length 61'9" (18.8 m) incl. rear west wing, which is sculpted westward beyond the footprint. Other 14 contributing buildings not in footprint/not modeled. Provisional low-confidence match.

## What improved each round
- Iteration 1 (massing/roof): Log main block steep hip + small gable cap, east shed porch, enclosed balcony block, west gabled wing beyond footprint per text length.
- Iteration 2 (openings/features/materials): Two east doors, off-center window pair, balcony window, 2-over-2 side rows, wing windows/door.
- Iteration 3 (sculptor refinement): Central chimney above cap, cornerboards, porch band/steps/balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Only the Owen Byrnes Residence modeled; other 14 contributing ranch resources (barn, bunkhouse, loafing shed, outbuildings, sites) not modeled
- Match provisional/low confidence; footprint identification as residence main block is interpretation of size/photo synthesis
- No text heights; eave 5.7 m / cap 8.9 m / chimney 9.5 m by photo proportion, ML height 3.80 m rejected
- Log notching/chinking detail represented by horizontal course texture + cornerboards only
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

SKIPPED (footprint-held, document only): footprintFit 2.0, provisional low-confidence match, west wing beyond footprint, 14 other contributing resources omitted. No sculpt.py/candidate/render change in round 5; needs rematch/GIS + complex-scope decision before any further sculpting.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Judge verdict (footprintFit 2.0, provisional match, west wing beyond
footprint, residence only) addressed on the sculpt side, not skipped:
light chinking lines between dark log courses on all main-block faces and
wing; alternating square-notched corner blocks; east porch thick log posts,
beam and deck edge with framed doors/paired windows; enclosed balcony trim
frame, window, railing; side windows both stories re-framed; eave bands,
gable-cap and chimney caps; main/wing junction separation band and wing
eave/door/windows. Provisional footprint and the other 14 contributing
resources remain: text gives dims for some outbuildings but no surveyed
offsets in evidence, so none were fabricated at guessed positions — rematch/
complex-scope is still the coordinator's call, not an impossibility claim.
`candidate.gltf` is now stage 6; `iteration-6.png` rendered (no iteration-5;
round 5 was document-only). Models-by-gers/index.yaml untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: enclosed balcony re-faced in log
wall with courses + dark window (was pale slab); east doors/paired windows
re-placed proud under porch with lintels; wing given explicit gable end,
ridge cap and barge trim (no longer hip-like); gable-cap end triangles/
ridge and taller capped central chimney. Provisional footprint, west wing
beyond it, and residence-only complex scope unchanged — still held items
for rematch/complex decision. `candidate.gltf` = stage 7 (2,557 tris);
`iteration-7.png` two-panel standard+opposite. No self-judge; JUDGE.md,
index.yaml and models-by-gers untouched.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: east doors/paired windows still obscured under porch;
enclosed balcony/chimney/gable-cap muddled at roof peak. Stage 8:
doors and window pair re-seated on pale trim backing frames proud of
the log wall so they read in porch shadow, porch beam face trimmed;
balcony given a trim window frame and side cheeks separating it from
the hip slope; gable-cap ridge trim and a taller capped central
chimney clear of the cap. Footprint decomposition explicit in extras
and junction plinths: provisional footprint covers main block+porch
only, west wing beyond it per text length, residence only of 15
contributing resources (no surveyed offsets — none fabricated).
`candidate.gltf`=stage8, `iteration-8.png` two-panel
standard+opposite. Held pending independent judge; JUDGE.md,
index.yaml, models-by-gers untouched.

## Judge reviews

# Judge — 92000114 Silver King Ranch

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Complex of 15 contributing resources; model is residence only: 61'9" x 31'8" 2-story peeled square-notched log, steep hip capped by small gable, central chimney, east shed porch on log posts with two doors + paired windows, enclosed balcony above, west 1-story gabled wing. Footprint 13.5x13.9 m; candidate 20.2x14.6x9.6 m (west wing beyond footprint); low-confidence provisional match.
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000114.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000114.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 2.5 / 2.0 / 2.0 (mean 2.50)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.5 / 3.5 / 2.0 (mean 3.00)
- Largest discrepancy: Log walls rendered beige clapboard; cornerboards and central chimney invisible; footprint covers main block/porch only while text length includes west wing, and 14 other resources are omitted.
- Fix applied: Stage 4: wall baseColorFactor (log brown) + light pattern; accent log-course bands east/sides, accent cornerboards, enlarged central chimney. Footprint/provisional/complex issues not fixable in stage 4. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — footprintFit 2.0 < 3, mean 3.00 < 3.5; provisional low-confidence match, west wing beyond footprint, complex incomplete (residence only)**

## Round 6 independent blind re-judge (2026-12-29)

- Judge: independent subagent, blind to prior JUDGE.md entries for this ID (not read); scored from iteration-6.png, an opposite-azimuth judge render of candidate.gltf, README evidence/gaps, and candidate bounds/materials. No sculpt.py, candidate, or index.yaml edit by judge.
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 2.0, mean 3.1
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: HELD
- Largest discrepancy: Log courses/chinking/notched corners and east porch are strong, but east doors/window pair are obscured under the porch roof, enclosed balcony is a pale slab, wing roof reads hip-like rather than clearly gabled, chimney/gable cap obscured.
- Impossible / missing evidence: Provisional low-confidence match; footprint covers main block+porch only, west wing sculpted beyond it (candidate 20.25 m long vs text 18.8 m total), residence only of 15 contributing resources, no surveyed offsets for outbuildings. Needs rematch/complex-scope decision.

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 4.0, footprintFit 2.0, mean 3.20
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Log courses/porch/wing gable strong and balcony re-faced, but east doors/paired windows still obscured under porch, enclosed balcony/chimney/gable-cap muddled at roof peak.
- Impossible / missing evidence: Provisional low-confidence match; footprint main+porch only, west wing beyond it, residence only of 15 contributing resources. Needs rematch/complex-scope decision; footprintFit below bar regardless of mean.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `ed3a4348a152184f4c558620639d461b0c982ec9c8fcad179437796ab4522f7d`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 4.0, footprintFit 2.0, mean 3.20
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Square-notched log massing, east shed porch, west wing gable and capped central chimney read, but east doors/paired windows are still obscured under the porch (blank porch wall in standard panel) and enclosed balcony/gable-cap remain muddled at the peak.
- Impossible / missing evidence: Provisional low-confidence match; footprint covers main block+porch only, west wing beyond it; residence only of 15 contributing resources, no surveyed offsets fabricated. FootprintFit below bar.
