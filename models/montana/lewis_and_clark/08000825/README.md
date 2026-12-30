---
nrhp_ref: 08000825
name: Broadwater, Charles A., House
state: montana
county: Lewis and Clark
city: Helena
address: 1104 Williams St.
gers_id: 4a4a2978-94bc-4095-adf1-865b14eef1ae
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/08000825/JUDGE.md
lon: -112.0886215
lat: 46.6053915
eave_height_m: 5.44
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000825.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000825.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000825
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/08000825/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.08861240000002
  lat: 46.6053784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000079cdab3aab055cc091b586527b4d474079cdab3aab055cc030116f9d7f4d4740014f5ab8ac055cc030116f9d7f4d4740014f5ab8ac055cc091b586527b4d474079cdab3aab055cc091b586527b4d4740
  bbox:
  - -112.088667
  - 46.605326
  - -112.088576
  - 46.605457
  index_anchor_offset_m: 1.61
---

# 08000825 Broadwater, Charles A., House — sculpting candidate (rebuild from scratch, tranche A)

1104 Williams St., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/08000825.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 819 triangles, 126323 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/08000825.pdf` / `.cache-nrhp-photos/08000825.pdf`
and viewed (contact sheets) where digitized. TEXT-ONLY: Photos PDF is not-digitized placeholder; placement from Section 7, left/right read south/north (inference).

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000825.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000825.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000825
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `4a4a2978-94bc-4095-adf1-865b14eef1ae`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.08861240000002, lat 46.6053784
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=False, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-4.18, 2.78],
  y[-5.79, 8.69]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Shingle-style gable block N-S, central vestibule, rounded sandstone bay, rear turret conical cap, rear porch, dormers.
- Iteration 2 (openings/features/materials): Double doors, circle stained windows, bay arch, south picture + gable casements, turret fixed window.
- Iteration 3 (sculptor refinement): Facade + north sandstone chimneys, belt/cornice bands, turret finial to 11.1 m, granite steps, balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- NO PHOTO: Photos PDF placeholder; all placement from Section 7 text, left/right read as south/north on east facade - inference labeled.
- FOOTPRINT MISMATCH: Overture/OSM rectangle 6.96x14.48m vs irregular plan; vestibule/bay/turret/cellar projections built per text beyond rectangle.
- Eave 6.1m/ridge 10.0m/finial 11.1m by 2.5-story proportion; ML height 5.44m below eave, generic total 10.19m similar to ridge.
- Garage, well house, granite fence excluded (separate/noncontributing). Scrollwork, octagon-shingle pattern, stained-glass colors simplified.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

SKIPPED (footprint-held, document only): footprintFit 2.5, candidate nearly twice the narrow footprint width (turret/bay/porch), text-only. No sculpt.py/candidate/render change in round 5; needs rematch/GIS review before any further sculpting.

## Round 6 (fix loop, stage 6 — sculptor, not judge)

Principal east detail proud (vestibule pediment band, circle windows, sandstone bay/chimney bands, finial collar, south picture proud); `iteration-6.png` two-panel standard+opposite. FOOTPRINT IMPOSSIBLE in current Overture: latest 2026-12-16.0 rechecked 2026-12-29 via STAC/range-read (no Overpass): same GERS rectangle 101 m2, 7.2x14.7 m, nearest other footprint 19.4 m away, no split/wider candidate. Text turret/bay/porch/vestibule cannot fit rectangle without falsifying form; needs OSM/Overture footprint split before footprintFit can pass. `candidate.gltf` = stage 6. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: east principal facade given siding
courses (ground), shingle courses (upper), belt divide and proud windows
both floors; circle stained windows enlarged as accent discs in trim rings;
vestibule pediment triangle + proud double door/corner trim; sandstone bay
accent arch glazing on east + angled faces; roof shingle coursing + ridge
cap, gable casements proud. Footprint-impossible rectangle and text-only
held items unchanged. `candidate.gltf` = stage 7 (1,706 tris);
`iteration-7.png` two-panel standard+opposite. No self-judge; JUDGE.md,
index.yaml and models-by-gers untouched.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: wall (0.45,0.36,0.28) and roof (0.42,0.34,0.26)
near-identical, one brown mass; circle stained windows and sandstone
bay glazing do not read; opposite facade near-blank. Stage 8 separates
the palette at stage 8 only: pale shingle/siding wall
(0.72,0.58,0.42), dark roof (0.28,0.24,0.20), teal stained-glass
accent (0.20,0.32,0.38), pale sandstone trim retained for
bay/chimneys/foundation; circle windows enlarged as teal discs in trim
rings, bay arch glazing teal and proud; west/rear facade fenestrated
both floors with belt/foundation bands and rear-porch columns +
entablature. Footprint decomposition explicit in extras and plinths:
Overture rectangle (101 m2, main block only) vs east vestibule, SE
bay, west turret/rear porch projections outside it.
FOOTPRINT-IMPOSSIBLE evidence kept unchanged: latest Overture
2026-12-16.0 recheck (round 6) same rectangle, no split/wider
candidate; form not shrunk to fit, text-only. `candidate.gltf`=stage8,
`iteration-8.png` two-panel standard+opposite. Held pending
independent judge; JUDGE.md, index.yaml, models-by-gers untouched.

## Judge reviews

# Judge — 08000825 Broadwater, Charles A., House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Text-only (index photoSynthesis: render is NPS placeholder): 2.5-story Shingle Style, wood shingle cladding/roofing, steeply pitched gable, asymmetrical facade, turret, extensive recessed rear porch (enclosed). Footprint 7.0x14.5 m; candidate 12.8x15.6x11.1 m (turret/bay/vestibule/porch well beyond narrow footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000825.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000825.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 2.5 / 2.5 (mean 3.00)
  - Final (iteration-4-judge): 3.5 / 3.0 / 3.5 / 3.5 / 2.5 (mean 3.20)
- Largest discrepancy: Shingle/siding rendered pale beige, sandstone trim indistinguishable; candidate nearly twice footprint width; turret finial oversize spike.
- Fix applied: Stage 4: darker shingle wall baseColorFactor + light pattern; accent shingle-course bands + flared belt course east, circle-window trim rings, turret finial collar. Footprint overshoot not fixable in stage 4. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — footprintFit 2.5 < 3, mean 3.20 < 3.5, text-only; footprint too narrow for sculpted turret/bay/porch, needs rematch/GIS review**

## Round 6 independent blind re-judge (2026-12-29)

Independent re-judge of stage-6 candidate (`iteration-6.png` two-panel +
`candidate.gltf` geometry/materials), scored from nomination text/index
evidence + renders + anchor-registry footprint WKB before reading round-6
sculptor claims; prior JUDGE scores not consulted. Rubric: Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >= 3, no category < 3, mean >= 3.5. No sculpt/index/
models-by-gers changes by judge; append only.

Scores: Footprint/anchor 2.0 | Massing/roof 3.0 | Openings/facade 2.5 | Detail/material 2.5 | Mean 2.500

Steep N-S gable, rear turret with finial, rounded bay and east vestibule are
present, but walls/roof/shingle/sandstone all render one brown, circle windows
and bay glazing barely read, and the east principal facade is largely blank.

Footprint verification: FOOTPRINT-IMPOSSIBLE claim VERIFIED in substance: registry WKB is a plain
101 m2 rectangle, 7.0x14.5 m, anchor verified=False; candidate plan is
12.8x15.6 m (1.84x footprint width), max 3.0 m outside, 84% of ground vertices
>0.5 m out. Section 7 text (irregular plan; projecting vestibule, rounded bay,
rear turret, recessed rear porch) cannot fit that rectangle without falsifying
form — the rectangle traces at most the main block. Caveat: 'impossible' applies
to siting/promotion on this GERS, not to the candidate geometry, which is built;
the claimed latest-Overture (2026-12-16.0) recheck and 19.4 m nearest-footprint
figures are not independently evidenced in local files. Needs footprint
split/rematch + GIS review; text-only (photos placeholder).

**Verdict: HELD**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 3a78119d46dd706cdcf0d8ddc373b2a670e660604aebca09c509085876c65fc4.

Scores F/M/O/D: 2.0 / 3.0 / 2.5 / 2.5 = 2.500

East courses/belt/proud windows added, but wall (0.45,0.36,0.28) and roof (0.42,0.34,0.26) baseColors remain near-identical: render is still one brown mass, circle stained windows and sandstone bay glazing do not read at scale, opposite facade near-blank. Footprint-impossible 101 m2 rectangle vs 12.8x15.6 m candidate unchanged, text-only.

Largest remaining fix: Footprint split/rematch first; then separate wall/roof/sandstone palette.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `36dce2a614ad86a06b539ae8021b06f025ec36126fc97eb2225ff9e0dccc3c0e`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 2.0, mean 3.10
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Palette separation works — pale walls, dark roof, teal stained glass, turret/bay/rear porch now read — but openings remain sparse/shard-like, circle windows tiny, and the candidate (12.8x15.6 m) cannot sit in the 101 m2 Overture rectangle.
- Impossible / missing evidence: FOOTPRINT-IMPOSSIBLE: latest Overture same rectangle, no split/wider candidate; text-only, vestibule/bay/turret projections beyond rectangle. FootprintFit below bar regardless of form.
