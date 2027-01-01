---
nrhp_ref: '81000261'
name: Osceola County Courthouse
state: iowa
county: Osceola
city: Sibley
address: SE corner 3rd Avenue and 8th Street
gers_id: 5a4e4a7a-549a-49fe-af9d-e8b3e6ff1e6e
status: held
held_reason: "Portico now two storeys but columns read thin/clustered under a small triangular pediment; photos show flat entablature/balustrade with oculi above paired tall sash, which still reads narrow."
footprint_problem: none
lon: -95.74934854
lat: 43.40209264
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000261.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000261.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000261
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: none
  held_reason: "Portico now two storeys but columns read thin/clustered under a small triangular pediment; photos show flat entablature/balustrade with oculi above paired tall sash, which still reads narrow."
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.74934854
  lat: 43.40209264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000e000000be6081f9f5ef57c00ed76a0f7bb34540b17e7dbef7ef57c0cd71135a7bb3454081841733f8ef57c02f1c638275b34540caaf7a1bf6ef57c023884e2a75b34540bea59c2ff6ef57c03c889d2974b34540ffaecf9cf5ef57c05fd4491174b345401d554d10f5ef57c018e0ccf973b3454041a1f9f7f4ef57c089c3883375b3454090d14bd6f2ef57c053b0c6d974b34540d1089167f2ef57c05cea7b687ab345400c040132f4ef57c04404d2b47ab3454048927b15f4ef57c0550d67237cb345408eaed2ddf5ef57c0a967e66e7cb34540be6081f9f5ef57c00ed76a0f7bb34540
  bbox: [-95.7495239, 43.4019768, -95.7491702, 43.4022349]
publishable: false
---

# 81000261 - Osceola County Courthouse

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

- Inventory: 1902-03, brick+stone; entrance porch with Roman Doric columns in antis; oculi surmounting windows above porch; tower/cupola/statue and original parapets removed 1961, parapets replaced; aluminum sash, windows partially filled.
- Photos (west+south): raised basement + two tall floors, flat parapet, raised corner piers, stone banding, two-storey south portico, paired tall windows. No cupola in nomination-era photos, none modelled.

## Match decision

**Reassigned within candidates**: top candidate `f63bddd5` (105.5 m2, 13.1 m from NRHP point) rejected as a fragment far too small for this courthouse; chosen `5a4e4a7a` named 'Osceola County Courthouse' (581.2 m2, civic, OSM+ML) despite 101.9 m from the NRHP point — name, size and SE-corner-of-3rd/8th address converge, the NRHP locator point evidently sits ~102 m east of the building. **footprintProblem: NRHP point displaced ~102 m from the named footprint; outline is irregular — main block + south porch projection + north rear projection — modelled as those three masses on the outline; rear projection height/form not photo-evidenced. Anchor unverified.**

## Stages

1. Massing: Main block 27.4x19.5 m on outline + south portico + north rear projection; basement+2 floors, parapet 12.5 m, corner piers 13.0 m; no cupola (removed 1961).
2. Openings/features: doors, windows, entrance features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette below. Candidate = stage 3, HELD.

## Palette / heights

Wall [0.55, 0.32, 0.24, 1], roof [0.25, 0.24, 0.23, 1], accent [0.16, 0.2, 0.24, 1], texture brick.
Eave 11.5 m, total 13.0 m (photo proportion / documented size).

## Gaps

- Rear (north) projection and east elevation not in photos; windows there regularised.
- Portico column count from photo/inventory, spacing estimated.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.00 (massing/roof 3.5, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.0); footprint_problem: none; status: held. Largest discrepancy: Entrance portico is a small one-storey porch; nomination/photos show a two-storey south portico with Roman Doric columns in antis and oculi above. Windows read as narrow slits vs paired tall sash. Fixes: Rebuild portico two storeys tall with Doric columns/antis and oculi; widen/ pair tall windows; verify rear-projection height. Regression/detail: Openings regular but too narrow (no irregular-overlap regression); silhouette checked: no cupola/statue correctly (removed 1961), corner piers present but weak. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Rebuilt south portico two storeys tall: full-height Roman Doric columns (r=0.42, to 10.55 m) between antae walls, entablature/frieze to parapet with oculi discs in the frieze, tall windows behind; all sash widened uniformly (1.25->1.7 m S/W, 1.6 m E/N) for paired-tall reading. Regression: bay rhythm/heights unchanged, windows regular; silhouette still no cupola (removed 1961), corner piers retained. Saved `rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains **held** pending independent re-judge; quality scores unchanged.

## Independent re-judge (2026-12-31, stage-5 candidate; did not sculpt/fix)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem: none; status: held; publishable: false. Prior mean 3.00 (+0.20). Largest discrepancy: Portico now two storeys but columns read thin/clustered under a small triangular pediment; photos show flat entablature/balustrade with oculi above paired tall sash, which still reads narrow. Fixes: Thicken/space Doric columns, flatten pediment to entablature/balustrade, pair and widen sash, enlarge oculi; verify rear projection. Regression/detail: Improved openings/features (+0.5 each); regression: triangular pediment silhouette not in photos. Windows regular, no cupola correctly (removed 1961), corner piers retained. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above.
