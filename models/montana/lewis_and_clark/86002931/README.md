---
nrhp_ref: '86002931'
name: Lincoln Lodge
state: montana
county: Lewis and Clark
city: Lincoln
address: Stemple Pass Rd.
gers_id: 5f33efd3-2101-4526-b5cb-82cb93c249a6
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/86002931/JUDGE.md
lon: -112.6817339
lat: 46.9562272
eave_height_m: 3.16
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002931.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002931.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002931
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/86002931/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.68174984444444
  lat: 46.95626332222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000007aea47799c2b5cc08bb84ac1647a47406e3c8ed59c2b5cc05fe57569687a47406b6c6578a22b5cc024e76965677a4740068d4fb7a22b5cc0f39e14f7697a474017c4f649a42b5cc0f442f0ae697a474094e5da06a42b5cc08a986d02677a4740109f2a95a62b5cc025d3fc8c667a4740040b163da62b5cc080588000637a47407aea47799c2b5cc08bb84ac1647a4740
  bbox:
  - -112.6820424
  - 46.9561463
  - -112.6814254
  - 46.9563588
  index_anchor_offset_m: 4.17
---

# 86002931 — Lincoln Lodge (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/86002931.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "two story, gable roofed log building constructed on a concrete foundation"
- "Measuring 32 feet in width and 80 feet in length"
- "Large, peeled unhewn pine and tamarack logs"
- "secured in the corners by overlapping full saddle notches"
- "One 4/4 and seven 6/6 double hung windows ... along the south elevation on both the first and second floors"
- "east gable end has three 6/6 double hung windows on each floor"
- "metal fire escape is attached in the center"
- "north side of the building has an identical fenestration as the south, in addition to a small, wood frame lean-to"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/86002931 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002931.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002931.pdf

## Materials / palette

Peeled pine/tamarack horizontal logs (clapboard texture + log-course bands), concrete foundation, metal-clad steep gable roof, wood-shingle gable ends. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 5.8 m, total 9.9 m.
Eave 5.8/ridge 9.9 by 2 stories+steep roof; Overture ML 3.16m rejected, flagged.

## Anchor

GERS `5f33efd3-2101-4526-b5cb-82cb93c249a6`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.6817498, 46.9562633 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at 7.4° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 24.4x9.75m two-story log block (text dims) aligned to footprint south/east edges, steep gable roof, concrete foundation band.
2. **Iteration 2** (`iteration-2.png`): Openings/features: 8 south bays both floors + door bay 5, identical north fenestration + lean-to, east gable 3/floor + upper gable window.
3. **Iteration 3** (`iteration-3.png`): Refinement: horizontal log courses, saddle-notch corner blocks, five gable brackets, east fire-escape platform/rails, stovepipe.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- ca.1960 west addition (non-contributing) and 1922 laundry building not modeled.
- West gable fenestration inferred (addition attached there).
- Door position south bay 5 from photo; text silent.
- Footprint merges other structures; lodge-only form aligned south+east, anchor unverified.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Round 6 (fix loop, stage 6 — sculptor, not judge)

Wall `baseColorFactor` set at stage 6 (log brown, was beige), south windows/door proud of log bands; `iteration-6.png` two-panel. FOOTPRINT IMPOSSIBLE in current Overture: latest 2026-12-16.0 rechecked 2026-12-29 via STAC/range-read (no Overpass): same GERS merged 632 m2, 46.8x23.3 m (lodge+ca.1960 addition/garage), no split candidate. Lodge-only form kept; needs footprint split before promotion. `candidate.gltf` = stage 6. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: light chinking lines between log
courses all faces; dark glazing panels + sash bars over cream slab windows
S/N/E; alternating trim/accent saddle-notch corner blocks; east gable
wood-shingle courses narrowing to ridge; five large eave brackets +
fire-escape platform/rail proud; metal roof seams + ridge cap. Merged-
footprint held item unchanged (lodge-only form kept). `candidate.gltf` =
stage 7 (5,080 tris); `iteration-7.png` two-panel standard+opposite. No
self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: chinking over-regular/bright; merged 628 m2 GERS vs
238 m2 lodge unchanged, promotion would claim addition/garage
footprint. Stage 8: chink lines toned down with a log-brown overlay
leaving a thin light line; footprint decomposition made explicit in
geometry (lodge corner markers, west junction band where the ca.1960
addition/garage merge in, lodge plinth line) and candidate extras
(lodge 24.4x9.75 m aligned S/E vs merged remainder unmodelled).
FOOTPRINT-IMPOSSIBLE evidence kept unchanged: latest Overture
2026-12-16.0 recheck (round 6) same merged polygon, no split
candidate, anchor unverified — lodge-only form kept, no addition/
garage fabricated. `candidate.gltf`=stage8, `iteration-8.png`
two-panel standard+opposite. Held pending independent judge;
JUDGE.md, index.yaml, models-by-gers untouched.

## Judge reviews

# JUDGE — 86002931 Lincoln Lodge (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 4/3.5/4/3/2 = 3.30
- Largest fix (stage 4): Darker peeled-log wall tone, proud log courses, east gable shingle band + east windows proud (stage 4).
- Final scores: 4/3.5/4/3.5/2 = 3.40
- Verdict: **HELD** — held reason: footprintFit 2.0 < 3: Overture footprint (628 m2, 46.9x23.5 m) merges lodge with ca.1960 west addition/garage; model is correct 32x80 ft lodge only, covering 0.42 of footprint - rematch/split footprint before promotion; anchor unverified
- Footprint: IoU 0.41, coverage 0.42, over 27 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 2-story log gable, 8 windows/floor south+north, 3/floor + gable window east, fire escape, saddle notches match text/photo.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/86002931 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002931.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002931.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.

## Round 6 independent blind re-judge (2026-12-29)

Independent re-judge of stage-6 candidate (`iteration-6.png` two-panel +
`candidate.gltf` geometry/materials), scored from nomination text/index
evidence + renders + anchor-registry footprint WKB before reading round-6
sculptor claims; prior JUDGE scores not consulted. Rubric: Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail, each /5.
Pass bar: footprint >= 3, no category < 3, mean >= 3.5. No sculpt/index/
models-by-gers changes by judge; append only.

Scores: Footprint 2.5 | Massing 4.0 | Roof 3.5 | Facade 3.5 | Identity 2.5 | Mean 3.200

Long 2-story log block, steep metal gable, regular south bays both floors,
east gable windows, fire escape and north lean-to read. Identity still weak:
flat dark-brown walls, cream slab windows, log courses/saddle notches/gable
shingles/brackets barely legible at render scale.

Footprint verification: FOOTPRINT-IMPOSSIBLE claim VERIFIED in substance: registry WKB is a merged
628 m2 polygon, bbox 46.9x23.5 m, anchor verified=False, vs text lodge
32x80 ft = 24.4x9.75 m (238 m2). Candidate sits mostly inside the merged
polygon (7% of ground vertices >0.5 m out, max 1.9 m), aligned to S/E edges —
so geometry is buildable, but siting within the merged GERS (lodge + ca.1960
addition/garage) is inferred and promotion on this GERS would claim the whole
merged footprint. Needs footprint split before promotion. Latest-Overture
recheck figures not independently evidenced locally.

**Verdict: HELD**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 c4477ea1f462862bebf96394e8603f0e256fc97d9fb9a684bec20f2a16b65d9d.

Scores F/M/O/D: 2.5 / 4.0 / 3.5 / 3.5 = 3.375

Chinking lines, dark glazing with sash bars, saddle-notch blocks, east gable shingles, brackets/fire escape and metal roof seams now give clear log-lodge identity; chinking is over-regular/bright. Merged 628 m2 GERS vs 238 m2 lodge unchanged — siting within merged polygon inferred, promotion would claim addition/garage footprint.

Largest remaining fix: Footprint split of lodge from ca.1960 addition/garage before promotion.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `513bc6e8b7b6b29225a9d0d8549d1818da06c4bd9bfb188bd33f280b97ad6ce3`
- Scores: massingRoof 4.0, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 2.5, mean 3.40
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Log-lodge identity is clear — saddle-notch corners, chinked log courses, regular 6/6 fenestration, lean-to and metal roof — though chinking is still bright/over-regular and east gable reads as a black void in opposite panel. Form would pass; siting does not.
- Impossible / missing evidence: Merged 628 m2 GERS vs 238 m2 lodge unchanged; lodge-only form aligned S/E within merged polygon, anchor unverified, ca.1960 addition/garage unmodelled. Footprint split required before promotion.
