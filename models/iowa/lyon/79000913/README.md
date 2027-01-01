---
nrhp_ref: '79000913'
name: Lyon County Courthouse
state: iowa
county: Lyon
city: Rock Rapids
address: 3rd and Story Sts.
gers_id: 6c12e239-81a2-4d44-b7e4-7c5989198bec
status: finished
held_reason: null
footprint_problem: none
lon: -96.16745534
lat: 43.43003470
eave_height_m: 13.6
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000913
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-10 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.16745534
  lat: 43.43003470
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000cd4de5feb40a58c0c91759d70db74540ca91297abb0a58c0c91759d70db74540ca91297abb0a58c0c62a4aae07b74540cd4de5feb40a58c0c62a4aae07b74540cd4de5feb40a58c0c91759d70db74540
  bbox: [-96.16769409179688, 43.4299201965332, -96.16728210449219, 43.430110931396484]
publishable: true
---

# 79000913 - Lyon County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures; windows are
regular rectangles/arches at evidenced bay rhythm. Index/county README are the
coordinator's; not touched here (any GERS reassignment below is for the
coordinator to apply). Status: **held, HELD pending independent re-judge (stage-5 candidate)**.
NPS PDFs cache-first in iowa nps-cache, sequential paced fetch, no 429.

## Evidence (nomination Section 7 / inventory read; photos viewed where digitized)

1916-17, Joseph Schwartz; loggia type, elongated plan ~110x71 ft, three-stage elevations, one-bay end pavilions, centred basement-level entrances; Bedford limestone (rusticated basement) lined with brick, mostly 2/2 sash with multi-light transoms, flat pilasters between windows on two-storey second stage, modillion cornice with wide frieze (blind medallions, triglyphs) below panelled parapet; main elevation nine-bay giant loggia with freestanding fluted columns, bronze doors recessed in slightly protruding vestibule with reclining stone lion above; side/rear slightly protruding centred frontispieces with paired pilasters, rear aedicular entrance. Photos: SE corner and main loggia front with columns, lion vestibule, parapet.

## Match decision

Index candidate 6c12e239 accepted: point-in-footprint, score 90, 670 m2, 32.0x20.8 m vs stated 33.5x21.6 m. footprintProblem: none. Anchor unverified (ring vertex-mean, offset in outline).

## Stages

1. Massing: footprint-locked volumes, roof forms, tower/pavilions/wing as evidenced.
2. Openings/features: doors, regular windows at evidenced bays, entrance steps, signature features.
3. Materials/refinement: bands/cornices/trim, texture + baseColorFactor wall colour.
5. Fix round addressing the independent judge's largest discrepancy (see Stage 5 section). Candidate = stage 5 (`rounds/stage-5.gltf` = `candidate.gltf`), HELD pending independent re-judge; stage-3 scores above unchanged.

## Palette / heights

Bedford limestone, rusticated basement, flat roof behind panelled parapet. Eave/cornice 13.6 m, parapet 14.8 m (Overture height 8.61 m is eave-underestimate; photo proportion used).

## Gaps

- Lion is a plain stone block on vestibule; fluting/medallions/triglyphs simplified to pilasters/discs/bands; skylight dome interior only, no exterior dome modelled (none in photos).
- No independent judge score claimed; held_reason above is the sculptor's honest uncertainty label.

## Independent judge (2026-12-31, stage 3)

Mean 3.40 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0); verdict HELD, footprint_problem none. Elongated Bedford-limestone block, flat roof behind panelled parapet, nine-bay loggia columns, pilasters, central vestibule/steps and side bay rhythm read, and footprint fits stated 110x71 ft (32.0x20.8 vs 33.5x21.6 m). But columns are thin vs giant freestanding loggia in photo, lion is token block, frieze/medallions/triglyphs and modillion cornice are thin bands, windows render as oversized merged strips, rusticated basement/end pavilions weak. Largest discrepancy: loggia scale/detail. Fix: thicken/taller columns with recessed bronze-door vestibule and legible reclining lion, deepen frieze/parapet, shrink sash to 2/2-with-transom proportions, strengthen basement rustication and end pavilions. Full review in JUDGE.md.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Thickened giant loggia columns r 0.34->0.52 m and moved them out to v=-13.35, deepened entablature/frieze (12.9-13.7 m) and panelled parapet (14.1-14.8 m, offset 0.22), enlarged frieze medallions to 1.1 m on the entablature face; lion rebuilt elongated with head and haunch blocks on the vestibule; all sash shrunk to regular 1.05-1.1 m 2/2-with-transom proportions at shortened heights so windows no longer merge into strips; rusticated basement strengthened (offset 0.24 + rustication joint bands) and end pavilions advanced to v=-13.5. Regression: nine-bay rhythm/pilasters unchanged, windows regular; lion/fluting/triglyphs still simplified at model scale. Saved `rounds/stage-5.gltf` (= candidate, stage=5, texture/wall baseColorFactor from stage 3 retained), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Re-Judge (independent, stage 5, 2026-12-31, Iowa W2-10)

Judge: independent re-judge agent (did NOT sculpt this building), 2026-12-31, Iowa W2-10 stage-5 re-judge.
Evidence: Nomination Text+Photos from nps-cache (Section 7 read: 110x71 ft, nine-bay giant loggia, reclining lion, frieze medallions/triglyphs, panelled parapet, rusticated basement, 2/2 sash with transoms; SE + loggia-front photos viewed), stage-5 render.png/candidate. No sculpt edits made by judge; cache-first, no NPS download needed (no 429).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

Verdict: **PASS** (finished/publishable).
footprint_problem: none
held_reason: null

Critique / largest discrepancy / fix instructions: Stage-5 fixes land: giant loggia columns thickened (r 0.52 m) and moved out, entablature/frieze and panelled parapet deepened, frieze medallions enlarged, lion rebuilt elongated with head/haunch on vestibule, sash shrunk to regular 2/2-with-transom proportions (no merged strips), rusticated basement strengthened, end pavilions advanced. Elongated Bedford-limestone block, flat roof behind parapet, nine-bay loggia, pilasters, central vestibule/steps and side rhythm read vs photos, and footprint fits stated 110x71 ft (32.0x20.8 vs 33.5x21.6 m). Remaining simplification (lion/fluting/triglyphs at model scale, dark flat roof slab in aerial render) is noted but does not drop any category below 3. Largest remaining discrepancy: lion/ornament simplification. No further fix required for pass; optional lion relief/fluting if iterated.

Regression/detail check: stage-5 vs stage-3 compared for regression/over-complication; opening regularity/bay rhythm (regular rectangles/arches, no merged strips) and silhouette details (tower/spire/clock/belfry, parapet, chimneys, ornament, signage) checked against nomination text/photos (or cited secondary evidence where not digitized) as noted above; render wireframe triangulation over glazing/roof slab was not counted as a geometry defect. No regression from stage 3 found beyond the discrepancies noted.
