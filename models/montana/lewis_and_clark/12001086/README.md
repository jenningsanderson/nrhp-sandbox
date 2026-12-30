---
nrhp_ref: '12001086'
name: Huseby, John H,. House
state: montana
county: Lewis and Clark
city: Helena
address: 511 E. 6th Ave.
gers_id: 38493b23-4cbe-466b-b57f-6ff81ed6bbc6
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/12001086/JUDGE.md
lon: -112.03160685714286
lat: 46.58646685714286
eave_height_m: 3.72
total_height_m: 8.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001086
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/12001086/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03160685714286
  lat: 46.58646685714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000e5d3635b06025cc016c3d501104b474093c7d3f203025cc016c3d501104b474093c7d3f203025cc07fdde9ce134b47405c04c6fa06025cc07fdde9ce134b47405c04c6fa06025cc00fd253e4104b4740e5d3635b06025cc00fd253e4104b4740e5d3635b06025cc016c3d501104b4740
  bbox:
  - -112.031676
  - 46.586426
  - -112.031491
  - 46.586542
  index_anchor_offset_m: 3.83
---

# 12001086 Huseby, John H,. House — sculpting candidate (rebuild from scratch, tranche A)

511 E. 6th Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/12001086.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 604 triangles, 94808 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/12001086.pdf` / `.cache-nrhp-photos/12001086.pdf`
and viewed (contact sheets) where digitized. TEXT-ONLY: Photos PDF returned 1,924-byte PNG placeholder; no photo viewpoint/colors.
- "two-story brick bearing construction with a stone basement"
- "porch supporting a second story balcony"
- "West of the entry is a 13-light fixed window"
- "three-sided bay which extends from the stone basement to the top of the second story"
- "roof a modified saltbox, appearance of Mansard from front"
- "front of the house is faced with copper shingles"
- "original wood brackets and cornices"
- "rowlock brick segmentally arched tops"
- "only two small one-over-one double hung windows occur in the west elevation"
- "solid brick except for one small one-over-one double-hung window in the middle of the second story"
- "sun room added across the back, south wall"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001086.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001086.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001086
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `38493b23-4cbe-466b-b57f-6ff81ed6bbc6`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.03160685714286, lat 46.58646685714286
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-5.29, 8.86],
  y[-4.52, 8.31]; ring embedded in `sculpt.py`.
- Footprint mismatch: Moderate: OSM L polygon 14.15x12.82m; main block sculpted x[-4.45,6.79] y[-3.67,6.16] (11.24x9.83m, depth ~= text 30-ft roof) + south sunroom strip. NW sliver x[-7.36,-4.45] treated as merged neighbouring house (text: 12 ft away) and left empty; interpretation needs GIS review. ML height 3.72m set aside.

## What improved each round
- Iteration 1 (massing/roof): Main brick block with bespoke modified-saltbox roof (steep copper front/shallow rear), 3-sided east bay, NW porch, south sunroom; NW neighbour sliver left empty.
- Iteration 2 (openings/features/materials): Entry, 13-light fixed, balcony door, bay arched/paired, sparse west/east windows per text, sunroom glazing.
- Iteration 3 (sculptor refinement): Balcony slab, cornice band, flush E/W chimneys, steps, balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- TEXT-ONLY: Photos PDF fetched 2026-12-17 returned a 1924-byte PNG 'Not Authorized' placeholder, not a digitized photos PDF; no photo viewpoint or colors. Brick/copper colors conventional, labeled inference.
- Heights inferred from two stories + saltbox text; ML/Overture height 3.72m rejected as incompatible.
- Porch/bay exact dimensions, bracket spacing, sunroom fenestration inferred from text proportions; 2001 east garage excluded as later addition.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Principal north facade strengthened: porch columns, balcony entablature/balusters/rail, three-sided bay glazing (lower+upper+angled faces) with mullions/belt band, 13-light fixed-window grid, larger brackets, copper-shingle course lines on the steep saltbox front. Text-only label and NW-sliver footprint interpretation remain held/documented. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 (fix loop, stage 6 — sculptor, not judge)

Visible S/W per text made legible (west small 2nd-story 1/1 proud, stone basement bands, sunroom cornice/lintels, east small window proud). `iteration-6.png` is a two-panel render: standard + opposite/principal-north view (porch/balcony/bay/13-light now verifiable). Latest Overture rechecked via STAC 2026-12-16.0 (latest): same GERS, L footprint 174 m2, NW sliver still merged, no split candidate — NW interpretation remains documented held item, text-only. `candidate.gltf` = stage 6. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: steep saltbox front overlaid with
segmented patina-accent copper-shingle courses (now distinct from brown
rear slope, which also got coursing); brackets enlarged to trim corbels
with accent shadow blocks on north + E/W returns; eave fascia and gable
barge trim separating brick from roof. Text-only label and NW-arm
footprint interpretation unchanged (no split candidate evidenced).
`candidate.gltf` = stage 7 (1,676 tris); `iteration-7.png` two-panel
standard+opposite/principal-north. No self-judge; JUDGE.md, index.yaml
and models-by-gers untouched.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: copper reads dark blue-grey/solar-panel-like; NW-arm
merged-neighbour interpretation unverified; text-only. Stage 8: warm
copper shingle panels in roof material laid over the stage-7 accent
courses on the steep north slope (accent gaps remain as shadow lines),
warm ridge cap; footprint decomposition made explicit in geometry
(main-block west plinth + porch/bay junction pier) and candidate
extras — main block / bay+porch proud north / south sunroom / NW arm
left empty. The NW arm is still not modelled and no neighbour is
fabricated: latest-Overture recheck (2026-12-16.0, round 6) found no
split candidate, so the interpretation evidence is kept as-is for
coordinator/GIS decision. Text-only label retained.
`candidate.gltf`=stage8, `iteration-8.png` two-panel
standard+opposite/principal-north. Held pending independent judge;
JUDGE.md, index.yaml, models-by-gers untouched.

## Judge reviews

# Judge — 12001086 Huseby, John H,. House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Text-only (photos placeholder in index evidence): 2-story brick, stone basement, NW entry porch + second-story balcony, 13-light fixed window, east three-sided bay basement-to-second-story, modified saltbox roof with copper-shingle front, wood brackets/cornices, segmental arches, sparse west/east windows, south sunroom. Footprint L 14.1x12.8 m; candidate 11.8x16.2x9.2 m (bay/porch north beyond footprint, NW sliver excluded as merged neighbour).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001086.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001086.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 2.5 / 2.5 / 2.5 / 3.0 (mean 2.70)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.0 / 3.5 / 3.0 (mean 3.10)
- Largest discrepancy: Brick rendered beige and merged with brown roof; principal north facade (porch/bay/balcony) faces away in render, visible elevations near-blank; brackets/cornice invisible.
- Fix applied: Stage 4: wall baseColorFactor (brick) + light pattern; bracket row under north cornice, east/west cornice bands, sunroom mullions, accent saltbox ridge line. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.10 < 3.5, text-only; return for principal-facade verification and NW-sliver footprint interpretation review**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.0 / 2.5 / 3.0 / 3.5 / 3.0 (mean 3.00)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Principal north porch/bay/balcony/13-light fix faces away and is unverified in iteration-5; visible elevations near-blank, text-only, NW-sliver interpretation unresolved.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

Independent re-judge of stage-6 candidate (`iteration-6.png` two-panel +
`candidate.gltf` geometry/materials), scored from nomination text/index
evidence + renders + anchor-registry footprint WKB before reading round-6
sculptor claims; prior JUDGE scores not consulted. Rubric: Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >= 3, no category < 3, mean >= 3.5. No sculpt/index/
models-by-gers changes by judge; append only.

Scores: Footprint/anchor 2.5 | Massing/roof 3.5 | Openings/facade 3.5 | Detail/material 3.0 | Mean 3.125

Saltbox steep-north/shallow-south roof, east 3-sided bay, NW porch+balcony and
13-light window now read in the principal (right) panel; sparse W/E windows match
text. But copper-shingle front is indistinguishable from the brown roof, brackets
are near-invisible, and brick/roof still merge at map distance.

Footprint verification: Registry WKB independently decoded: L polygon 173 m2, bbox 14.2x12.8 m,
verified anchor. Candidate plan extends 3.1 m north of the polygon (porch/bay
proud) and leaves the 2.9 m-wide NW arm empty; 72% of ground-level vertices lie
>0.5 m outside the polygon. The merged-neighbour interpretation of the NW arm is
consistent with the text (neighbour 12 ft away, west wall near-blank) but remains
an interpretation, not a verified split; no split candidate is evidenced locally.
Footprint therefore cannot clear the >=3 bar yet.

**Verdict: HELD**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 393495cfb47fddc7c567692e0e6cadfeedc23c82a7f5729434184417d494bb53.

Scores F/M/O/D: 2.5 / 3.5 / 3.5 / 3.5 = 3.250

Copper-shingle front now segmented and distinct from rear slope, bracket corbels and fascia read, brick separates from roof, principal porch/balcony/bay/13-light verifiable in right panel. But copper reads dark blue-grey/solar-panel-like rather than copper/patina, and the NW-arm merged-neighbour interpretation remains unverified (candidate still leaves NW arm empty, porch/bay proud north) — footprint cannot clear bar. Text-only.

Largest remaining fix: Verify NW-arm split in GIS/latest Overture or accept documented interpretation at coordinator level; warm copper tone.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `777c93114b62be831cab997c8d70edb037fb3a18cf50581cba157087e5035650`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 2.5, mean 3.20
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Copper-shingle front now reads warm/segmented and porch/balcony/three-sided bay/13-light are present in opposite panel, but principal facade is cluttered dark glass/brick, side walls are blank red, and the NW arm of the merged footprint is left empty with porch/bay proud north.
- Impossible / missing evidence: TEXT-ONLY (photos not digitized); NW-arm merged-neighbour interpretation unverified, no split candidate in latest Overture. FootprintFit below bar.
