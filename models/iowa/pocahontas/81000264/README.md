---
nrhp_ref: '81000264'
name: Pocahontas County Courthouse
state: iowa
county: Pocahontas
city: Pocahontas
address: Court Square
gers_id: 78724da5-2887-4d09-89be-f4b538cb9151
status: finished
held_reason: null
footprint_problem: none
lon: -94.66886367
lat: 42.73714970
eave_height_m: 13.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000264
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.66886367
  lat: 42.73714970
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000f73aa92fcbaa57c0e12aaad95e5e454023a4c920d2aa57c05ea8b2de5e5e4540ac42b923d2aa57c0b69613fe565e4540b6792d32cbaa57c039190bf9565e4540f73aa92fcbaa57c0e12aaad95e5e4540
  bbox: [-94.6690759, 42.7370292, -94.6686515, 42.7372702]
publishable: true
---

# 81000264 - Pocahontas County Courthouse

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

- Inventory: 1923, Proudfoot, Bird & Rawson, stone, austere neoclassicism / Greco-Roman, upper window portions blocked in.
- Photos (south+east): basement + two tall floors + attic slit-window parapet storey, nine pilastered bays, triple-arched central entrance, central raised block, heavy cornice, chimney.

## Match decision

Top candidate `78724da5` accepted: named 'Pocahontas County Courthouse', point-in-footprint, 926.4 m2, 34.7x26.6 m. **footprintProblem: checked — plain rectangle, no entrance-step projection; Overture height 9.71 m is below the photo-evidenced basement+2 floors+attic (~13.5 m to parapet modelled). Anchor unverified.**

## Stages

1. Massing: Stone block 34.7x26.6 m, nine-bay pilastered south front, triple-arch entrance, attic parapet, central raised block to 14.6 m.
2. Openings/features: doors, windows, entrance features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette below. Candidate = stage 3, HELD.

## Palette / heights

Wall [0.76, 0.71, 0.62, 1], roof [0.32, 0.32, 0.32, 1], accent [0.18, 0.22, 0.26, 1], texture ashlar.
Eave 13.0 m, total 14.6 m (photo proportion / documented size).

## Gaps

- North/west elevations regularised.
- Blocked upper window portions not distinguished in glazing.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.40 (massing/roof 3.5, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 4.0); footprint_problem: none; status: held. Largest discrepancy: Central raised block renders as a stray triangular wedge/prism on the flat roof, not the low central raised parapet block in photos; attic slit-window storey and triple-arched entrance are weak. Named rectangle footprint itself fits well. Fixes: Replace roof wedge with low rectangular central raised block aligned to bays; add attic slit windows, strengthen triple-arch entrance and cornice. Regression/detail: Nine-bay rhythm regular, no window regression; silhouette detail failure is the roof wedge (detail pass), chimney present. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Replaced roof wedge/pediment panel with low rectangular central raised parapet block aligned to bays (11.6 m wide, cap 14.45 m, segmented cap + strip roof slab so it renders rectangular), frieze + slit windows on block, strengthened attic slits, triple-arch entrance piers/entablature/wider steps, heavier cornice. Regression: nine-bay rhythm and window regularity unchanged; flat-roof silhouette with central block only. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **PASS**, mean 3.50 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0); footprint_problem: none; status: finished; publishable: true. Prior mean 3.40 (+0.10). Largest discrepancy: Improved features (+0.5): roof wedge replaced by low rectangular central block with slits/frieze, triple-arch entrance and cornice strengthened. Nine-bay rhythm/window regularity unchanged, no regression. Fixes: Optional: raise/centre roof block slightly, strengthen triple-arch recess and attic slits. Regression/detail: Improved features (+0.5): roof wedge replaced by low rectangular central block with slits/frieze, triple-arch entrance and cornice strengthened. Nine-bay rhythm/window regularity unchanged, no regression. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
