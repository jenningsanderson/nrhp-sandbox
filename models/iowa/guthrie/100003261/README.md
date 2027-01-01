---
nrhp_ref: '100003261'
name: Yale High School Gymnasium
state: iowa
county: Guthrie
city: Yale
address: 414 Lincoln St.
gers_id: a922ef7c-70d0-4b89-ad03-7fec0f5da046
status: held
held_reason: "independent re-judge mean 3.30 below bar / footprint too-small; see JUDGE.md Re-Judge"
footprint_problem: too-small
lon: -94.35712082
lat: 41.77439428
eave_height_m: 5.9
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003261
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-7 stage-5 HELD; see JUDGE.md Re-Judge"
  footprint_problem: too-small
  held_reason: "independent re-judge mean 3.30 below bar / footprint too-small; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.35712082
  lat: 41.77439428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (geometry supplied for wave)
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000140000006b73ad07dd9657c037be9b1320e3444077ab9d17dd9657c0f6baa0191fe34440185e49f2dc9657c03235ae241ee34440d729a09adc9657c05ca0ee4d1de34440ad09b31adc9657c0fdb15aaa1ce34440727ed470db9657c063635e471ce34440137937bbda9657c027a7d13f1ce344404f4f690eda9657c074fc61951ce34440e456f77ed99657c027e9503c1de344403ee7131ed99657c074f629221ee34440b51a12f7d89657c02c723e2b1fe34440fc0e8f0ed99657c0ccab843820e344408b259b61d99657c03c331c2a21e34440a208a9dbd99657c0951cc1d721e34440a8dce973da9657c000e7204322e344402529441bdb9657c083972a6222e34440ad9685c0db9657c03670ac3022e34440a12de752dc9657c02aae85b421e344401e3526c4dc9657c0198b4bfa20e344406b73ad07dd9657c037be9b1320e34440
  bbox: [-94.35724639892578, 41.774295806884766, -94.35697937011719, 41.77449035644531]
publishable: false
---

# 100003261 - Yale High School Gymnasium

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement, judged HELD), `stage-5.gltf` (fix round =
candidate, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. Regular strip-built windows throughout (no bowtie/X openings); wall
material carries `baseColorFactor`. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, independent-judged HELD at stage 3; stage-5 fix done, held pending re-judge**. Nomination fetched cache-first (not in iowa nps-cache;
sequential paced fetch, no 429) and Section 7 read, photos viewed as noted
below; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1932, one-storey round gymnasium, roughly 77 ft diameter (23.5 m), 242 ft circumference, basement under south half, stage south. Load-bearing hollow clay tile block, polychrome red/dark red/brown/yellowish-brown, raked/ridged exterior. Conical tarpaper roof (2000), no gutters. NW main entrance double metal door, concrete lintel inscribed '19 Yale Gym 32', ghost outline of gabled cantilevered porch; second door SE, third SW, fourth SSE to stage/locker stairs, former SW locker door filled, blocked catwalk door above SW at 11 courses. Square windows: higher rows six east and six west lighting court, stage-level south (one brick-filled), basement south filled with concrete block/brick, no north windows. Concrete crawlspace vents east/west ground level. Two square roughened polychrome brick chimneys flank stage, stacks rise above conical roof. Figures 3-5 viewed in Text PDF; Photos PDF not digitized.

## Match decision / footprintProblem

Index candidate kept: name 'Old Yale school gymnasium', point-in-footprint, polygon overlap 0.99, round 19-vertex outline 20.9x20.7 m. But documented diameter 23.5 m vs footprint ~20.8 m and area 336 vs ~433 m2: footprintProblem too-small. Model built to footprint diameter, proportions preserved. Anchor vertex-mean, unverified.

## Stages

1. Massing: footprint-locked volumes/roofs/towers/porches as evidenced.
2. Openings/features: regular rectangular/arched openings at documented bay counts.
3. Materials/refinement: bands/cornice/coursing/trim, palette below. Judged HELD (see JUDGE.md).
5. Fix round addressing judge's largest discrepancy (regular windows kept, wall `baseColorFactor` kept): eave rim/fascia ring, clearer conical pitch (apex 9.1 m), chimneys shrunk to photo scale (w 0.42, top 8.85 m), square windows/doors toned pale-grey (accent [0.68, 0.72, 0.72, 1]); footprint kept too-small (not redrawn beyond Overture footprint). Candidate = stage 5 (`rounds/stage-5.gltf`), held pending independent re-judge; scores above are stage-3 judge scores, not re-judged.

## Palette / heights

Polychrome red-brown clay tile (wall baseColorFactor), dark tarpaper cone, pale Plexiglas square windows, concrete lintel/vents. Eave 5.9 m, total 9.1 m at cone apex (chimneys 8.85 m) (photo proportion). Wall [0.55, 0.3, 0.22, 1] (baseColorFactor set, texture brick), roof [0.25, 0.24, 0.23, 1], accent [0.68, 0.72, 0.72, 1].

## Gaps

- Model diameter follows too-small footprint, not 77 ft; tile colour variation simplified to base colour + coursing; interior court/stage not modelled.
- Independent judge complete 2026-12-31 (see JUDGE.md); footprint verdict confirmed by judge.

## Independent judge (2026-12-31, did not sculpt)

**HELD** mean 3.40 — massing/roof 4.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5; footprint_problem `too-small`. Largest discrepancy: Footprint ~20.8 m vs documented ~77 ft (23.5 m) diameter shrinks the round gym; conical roof reads as a flat dark disc without eave rim and the two chimneys are oversized/tall vs photos. Full review in `JUDGE.md`.

## Stage-5 fix (2026-12-31, held pending re-judge)

Eave rim/fascia ring, clearer conical pitch (apex 9.1 m), chimneys shrunk to photo scale (w 0.42, top 8.85 m), square windows/doors toned pale-grey (accent [0.68, 0.72, 0.72, 1]); footprint kept too-small (not redrawn beyond Overture footprint). Regular strip-built windows throughout (no bowtie/X/irregular-overlap regression); wall material carries `baseColorFactor`. Render `render.png` regenerated from stage-5 candidate. Not re-judged yet; verdict/scores remain stage-3 HELD.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.30 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5); status `held`, publishable: false, footprint_problem: too-small. Prior stage-3 mean 3.40. See JUDGE.md Re-Judge for critique/fixes. No sculpt edits made by re-judge.
