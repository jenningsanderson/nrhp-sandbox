---
nrhp_ref: 100008051
name: Naval Aviation Supply Depot Personnel Camp Quonset Hut 33
state: hawaii
county: Honolulu
city: Pearl City
address: 955 Kamehameha Hwy. (TMK 9-7-023:0)
gers_id: c9b8e5ce-afbf-4ec6-b6e9-282158b829fd
status: held
held_reason: "assumptive nearest match (10.1 m, sole candidate); identity unverified by name/address; nomination not digitized"
footprint_problem: unsure-match
lon: -157.976190775
lat: 21.393082874999998
eave_height_m: 0.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008051
  materials_status: not-digitized-substitute
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 4.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: unsure-match
  held_reason: "assumptive nearest match (10.1 m, sole candidate); identity unverified by name/address; nomination not digitized"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "not-digitized-substitute (no photos)"
sculpt: sculpt.py
anchor:
  lon: -157.976190775
  lat: 21.393082874999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a9f4b8143cbf63c069e4f38aa7643540582fd0ff3cbf63c0798b2c3eaa6435406f850bd43dbf63c069577c9e9a643540a5fa29e93cbf63c02f3196e997643540a9f4b8143cbf63c069e4f38aa7643540
  bbox: [-157.9762974, 21.392943, -157.9760841, 21.3932227]
publishable: false
---

# 100008051 - Naval Aviation Supply Depot Personnel Camp Quonset Hut 33

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD at stage 3 (prior mean 3.20); stage-5 fix pending independent re-judge.

## Evidence

NPS Text/Photos not digitized. Substitute nomination text via search index: Other: Quonset hut; foundation concrete, walls/roof metal; 1944 galley storehouse, Manana Barracks, sole survivor of ~100. Footprint 28.4x12.4m matches large 40x100ft warehouse Quonset type; semicircular corrugated-steel arch modelled. No photos viewed.

## Match decision

Chosen c9b8e5ce nearest 10.1m (assumptive, <=25m), sole plausible candidate; 28.4x12.4m = 93x41ft matching 40x100ft Quonset warehouse type. Home Depot 0994cc70 rejected (named different, 130m).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.
4. Independent judge gate: HELD, mean 3.20 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Invented, identical end elevations (door + paired X-muntin windows + high window) on pale stucco bulkheads, where evidence gives only 'metal Quonset, openings unknown'. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): End bulkheads recoloured/retextured as corrugated metal matching the arch, with vertical corrugation bars and transverse arch ribs; invented identical window pairs and the unevidenced ridge vent removed; openings simplified to one large warehouse door on the east end and a personnel door plus louver vents on the west, explicitly conjectural (generic to the 40x100 ft warehouse Quonset type, no photo evidence). Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Wall [0.62, 0.65, 0.6, 1], roof [0.55, 0.58, 0.54, 1], accent [0.2, 0.24, 0.2, 1], texture
stucco. Eave 0.4 m, total 6.2 m.

## Gaps

nomination not digitized; assumptive nearest match; end openings generic to type. Footprint problem: assumptive-nearest.
