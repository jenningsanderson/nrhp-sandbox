---
nrhp_ref: '83000368'
name: Humboldt Free Public Library
state: iowa
county: Humboldt
city: Humboldt
address: 30 6th St., N.
gers_id: f024bcfd-80bd-408c-a4ee-8ee6fa8cb635
status: held
held_reason: "independent re-judge mean 3.10; footprint too-big (original plus 1992 extension) so footprint fit 2.5 fails gate; east front length compressed; see JUDGE.md"
footprint_problem: too-big
lon: -94.21652465
lat: 42.72193665
eave_height_m: 6.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000368.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000368.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000368
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "independent re-judge mean 3.10; footprint too-big (original plus 1992 extension) so footprint fit 2.5 fails gate; east front length compressed; see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-4 stage-5 HELD mean 3.10 (prior stage-3 2.70); see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.21652465
  lat: 42.72193665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000fa449e24dd8d57c037ce5c96655c4540ae2990d9d98d57c0fc3fe2b2655c454096fecaefd98d57c070bac0406b5c4540e219d93add8d57c0ab483b246b5c4540fa449e24dd8d57c037ce5c96655c4540
  bbox: [-94.2166278, 42.7218502, -94.2164215, 42.7220231]
publishable: false
---

# 83000368 - Humboldt Free Public Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge-fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held** (independent re-judge stage 5, see below) (stage-3 independent judge 2026-12-31 HELD, see JUDGE.md; stage-5 fix re-judged below). Nomination
Text+Photos PDFs digitized, downloaded sequentially paced to cache and
read/viewed; Mapillary not needed (photos sufficient).

## Evidence (nomination description read; photos viewed)

1908-09 Carnegie library, Hallett & Rawson, parapetted block with distyle portico fronting projecting central pavilion, rock-faced stone walls, Tuscan portico, Type III plan; inventory photo: raised basement + one tall storey, flat parapet with raised centre, paired tall windows flanking portico, aluminium replacement sash/door. Original size 60 ft 4 in x 34 ft; north entrance/extension added 1992.

## Match decision

REASSIGNED in nearby extract: index top 3e93d4e6 (420 m2, 24x23 m) is a merged block west of 6th St and does not match 18.4x10.4 m original; chosen f024bcfd (OSM+ML) at 30 6th St N locality, 16.5x19.1 m = original plus 1992 north extension, hence too-big. Name/address/size converge; NRHP point displaced ~270 m west. **footprint_problem: too-big**. Anchor unverified
(footprint ring vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3; independent judge HELD mean 2.70, see JUDGE.md.

## Palette / heights

Wall [0.72, 0.66, 0.56, 1] (baseColorFactor set, texture stone), roof [0.34, 0.33, 0.32, 1],
accent [0.17, 0.21, 0.25, 1]. Eave 6.4 m, total 7.0 m
(documented size / photo proportion).

## Gaps

- Extension form regularised; portico column pairing from photo.
- Silhouette checked against photos: no statue/spire/cupola added where none documented.

## Independent judge (2026-12-31, did not sculpt)

HELD, mean 2.70 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 2.5); footprint_problem `too-big`; publishable false. Full critique/fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31)

Rotated composition to judge axis: original Carnegie block front EAST (documented 10.4 m depth west from east face, within footprint), projecting pavilion + distyle Tuscan portico east with true triangular pediment, regular 3+3 tall windows (plus basement row) flanking pavilion, 1992 lower extension wrapping west+north with north entrance. Footprint_problem `too-big` retained (original+extension outline). Candidate = `rounds/stage-5.gltf`; regular windows, `baseColorFactor` materials; render refreshed. Scores above were the stage-3 judge scores; superseded by the independent re-judge below.

## Independent re-judge (2026-12-31, Iowa W2-4 stage 5, did not sculpt)

HELD, mean 3.10 (massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5); prior stage-3 mean 2.70; footprint_problem `too-big`; status `held`, publishable false. Stage-5 axis fix verified: original Carnegie block now fronts EAST with projecting pavilion, distyle portico under a true triangular pediment, regular 3+3 tall windows plus basement row flanking the pavilion, and the 1992 lower extension wraps west+north with a north entrance. Largest discrepancy: east front length is 14.0 m vs documented 60 ft 4 in (18.4 m), compressing the 3+3 rhythm; portico has 2 columns vs the photo's paired columns each side; footprint still covers original plus extension (too-big, footprint fit 2.5, gate fail). Pediment apex (7.35 m) exceeds stated total height 7.0 m. Full critique/fixes in `JUDGE.md`.
