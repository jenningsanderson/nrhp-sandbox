---
nrhp_ref: '03000823'
name: Humboldt County Court House
state: iowa
county: Humboldt
city: Dakota City
address: 203 Main St.
gers_id: 2977b826-ca39-41e5-9009-f5912b7d3b7a
status: held
held_reason: "independent re-judge mean 3.10; footprint too-big (40.8 m outline vs documented 32.0 m length) so footprint fit 2.5 fails gate; see JUDGE.md"
footprint_problem: too-big
lon: -94.205081
lat: 42.72182
eave_height_m: 13.4
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000823
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "independent re-judge mean 3.10; footprint too-big (40.8 m outline vs documented 32.0 m length) so footprint fit 2.5 fails gate; see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-4 stage-5 HELD mean 3.10 (prior stage-3 2.80); see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.205081
  lat: 42.72182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000088f2052d248d57c0425c397b675c4540ff3c0d18248d57c051da1b7c615c45406f1118eb1b8d57c0043dd4b6615c4540f8c610001c8d57c0f5bef1b5675c454088f2052d248d57c0425c397b675c4540
  bbox: [-94.205333, 42.721725, -94.204829, 42.721915]
publishable: false
---

# 03000823 - Humboldt County Court House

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

1938-39 PWA Moderne, 3 storeys approx 44 ft, rectangular 105x66 ft, gray brick + Bedford limestone, Mankato/Kasota entrance surround, south front 9 bays with 5 centre bays two-storey courtroom windows, raised basement, wide stone watertable, stone panels/lintels/sills, cast-bronze lettering, 3-band stone cornice, centred entrance with stepped surround, carved eagle keystone, granite steps between stone balustrades, sides 6 bays, rear centre entrance + 5 bays each side. Photos: flat parapet, no tower/cupola/statue.

## Match decision

REASSIGNED in nearby extract: index top 6ac7b7e1 (167 m2, 17x12 m) is far too small for documented 32x20 m courthouse and sits in Humboldt; chosen 2977b826 at Dakota City Main St (USGS/Wikipedia locality), 41x20 m - depth exact, length ML-overmerged, hence too-big. Address/size/axis converge; NRHP point displaced ~900 m west. **footprint_problem: too-big**. Anchor unverified
(footprint ring vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3; independent judge HELD mean 2.80, see JUDGE.md.

## Palette / heights

Wall [0.62, 0.6, 0.56, 1] (baseColorFactor set, texture brick), roof [0.3, 0.3, 0.31, 1],
accent [0.16, 0.2, 0.24, 1]. Eave 13.4 m, total 13.9 m
(documented size / photo proportion).

## Gaps

- Length overstatement spreads 9 bays; eagle/lettering not modelled as geometry.
- Silhouette checked against photos: no statue/spire/cupola added where none documented.

## Independent judge (2026-12-31, did not sculpt)

HELD, mean 2.80 (massing/roof 2.5, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 2.0); footprint_problem `too-big`; publishable false. Full critique/fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31)

Trimmed model length to documented 105 ft (32.0 m, depth 20.0 m) centred within the 40.8 m too-big footprint; regular 9-bay south front at 3.2 m rhythm (5 centre two-storey courtroom windows), 6-bay sides, rear centre+5+5; basement band toned to wall gray with stone watertable only, entrance surround articulated as stepped limestone piers/lintel/panel with keystone + lettering band (no tower/statue). Footprint_problem `too-big` retained for the outline. Candidate = `rounds/stage-5.gltf`; regular windows, `baseColorFactor` materials; render refreshed. Scores above were the stage-3 judge scores; superseded by the independent re-judge below.

## Independent re-judge (2026-12-31, Iowa W2-4 stage 5, did not sculpt)

HELD, mean 3.10 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 2.5); prior stage-3 mean 2.80; footprint_problem `too-big`; status `held`, publishable false. Stage-5 fix verified: model trimmed to documented 105x66 ft (32.0x20.0 m) centred in the outline, regular 9-bay south front at 3.2 m rhythm with 5 centre two-storey courtroom windows, 6-bay sides, rear centre+5+5, basement toned to wall gray with stone watertable, stepped limestone entrance surround with keystone/lettering band; no tower/cupola/statue. Largest discrepancy: the Overture outline itself is still 40.8 m long (+28%), so the correctly-sized model no longer fills its footprint (footprint fit 2.5, too-big, gate fail); eagle/lettering remain token bands and entrance surround still reads pale/protruding vs photo. Full critique/fixes in `JUDGE.md`.
