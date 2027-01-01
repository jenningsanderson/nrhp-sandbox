---
nrhp_ref: '77001504'
name: Carnegie Library
state: iowa
county: O Brien
city: Sheldon
address: 321 Tenth Street
gers_id: 5c2ac0b1-90dd-4277-ae99-9c3746cf2adc
status: held
held_reason: "Pediment/columns now present but pavilion still reads narrow at render edge and side windows are sparse singles vs photographed grouped tall windows; library/garage split estimated in merged L outline."
footprint_problem: too-big
lon: -95.85418171
lat: 43.17981935
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001504
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "Pediment/columns now present but pavilion still reads narrow at render edge and side windows are sparse singles vs photographed grouped tall windows; library/garage split estimated in merged L outline."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.85418171
  lat: 43.17981935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000b00000066005e55acf657c049939c5d089745406c02b111adf657c033d307dc049745401fad20bcacf657c01b6327bc0497454095dd825badf657c0ca9e4ec30197454008180225aaf657c00c66023400974540146a9780a9f657c05e2adb2c039745406ec905c2a9f657c0b75b374a0397454014538e6ea9f657c01b9139e004974540a33b889da9f657c021c43afa04974540afd2382fa9f657c0df86bdf50697454066005e55acf657c049939c5d08974540
  bbox: [-95.8543309, 43.1796937, -95.8540762, 43.1799428]
publishable: false
---

# 77001504 - Carnegie Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held, HELD**. Nomination
Text+Photos PDFs digitized and read/viewed (cache-first, NPS pdfhost);
Mapillary not needed.

## Evidence (nomination/inventory description read; photos viewed)

- Section 7: 1908 Beaux Arts, one storey 54x60 ft, rusticated limestone raised foundation, yellow brick, tiled hip roof, west-rear brick chimney, projecting pedimented entrance pavilion, Ionic entablature, two Tuscan columns in rusticated pilasters, semicircular doorway, 2 windows/side + 1 each side of pavilion (label molds), 6 narrow rear windows, modillion cornice, low flat-roofed concrete-block rear garage.
- Photos: south front + east/west sides confirm pavilion, columns, hip roof, tall windows.

## Match decision

Top candidate `5c2ac0b1` accepted: Overture name 'Prairie Historical Museum' = the library's museum use (nomination present use: museum), 2.9 m from NRHP point, 387.1 m2. **footprintProblem: outline is an L merging the 54x60 ft library with the rear concrete-block garage (and a west rear step); modelled split at v=5.5, garage low/flat-roofed; split line estimated from outline notch, not surveyed. Anchor unverified.**

## Stages

1. Massing: One-storey yellow-brick block 16.8x17.5 m, hip roof to 9.15 m, pedimented pavilion+columns, rear garage.
2. Openings/features: doors, windows, entrance features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette below. Candidate = stage 3, HELD.

## Palette / heights

Wall [0.78, 0.62, 0.36, 1], roof [0.45, 0.28, 0.2, 1], accent [0.2, 0.26, 0.3, 1], texture brick.
Eave 6.4 m, total 9.4 m (photo proportion / documented size).

## Gaps

- Library/garage split inside merged outline estimated.
- Label molds/dentils approximated by trim/modillion blocks.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.10 (massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held. Largest discrepancy: Pedimented entrance pavilion is nearly flat/absent in render and Tuscan columns are token; rear garage roof slopes like the main hip instead of low flat concrete-block roof. L outline merges library+garage, split estimated. Fixes: Raise triangular pediment + Ionic entablature, full-height Tuscan columns in rusticated pilasters, semicircular doorway; flatten garage roof; confirm library/garage split. Regression/detail: Window rhythm regular (2/side + pavilion flankers plausible); silhouette: hip+chimney correct, pediment is the missing silhouette detail. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Raised entrance pavilion to full eave height and projected it, triangular pediment to 8.35 m with oculus, Ionic entablature + dentil brackets, full-height Tuscan columns (r=0.38) between rusticated pilasters with rustication joints, larger semicircular arched doorway; rear garage lowered with flat slab roof (3.08 m) instead of hip-like slope. Regression: window bays regular/unchanged; library/garage split still estimated (identity caveat unchanged). Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.10 (+0.10). Largest discrepancy: Pediment/columns now present but pavilion still reads narrow at render edge and side windows are sparse singles vs photographed grouped tall windows; library/garage split estimated in merged L outline. Fixes: Widen pavilion/pediment, group side windows as photographed, confirm library/garage split. Regression/detail: Improved features (+0.5), garage flat roof now reads; no window-irregularity regression, hip+chimney silhouette correct. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
