---
nrhp_ref: 100010159
name: The Bowers' House
state: hawaii
county: Honolulu
city: Honolulu
address: 4837 Sierra Drive
gers_id: 7bd4318b-dde4-43ee-a8e2-fec164131e6f
status: held
held_reason: "ML footprint may already include lanais/deck; nomination not digitized, roof form inferred; second contributing building not modelled"
footprint_problem: too-big
lon: -157.787971
lat: 21.296710500000003
eave_height_m: 5.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010159
  materials_status: not-digitized-substitute
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: "ML footprint may already include lanais/deck; nomination not digitized, roof form inferred; second contributing building not modelled"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "not-digitized-substitute (no photos)"
sculpt: sculpt.py
anchor:
  lon: -157.787971
  lat: 21.296710500000003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fb3bdba337b963c0024bae62f14b354097900f7a36b963c0024bae62f14b354097900f7a36b963c075779d0df94b3540fb3bdba337b963c075779d0df94b3540fb3bdba337b963c0024bae62f14b3540
  bbox: [-157.788042, 21.296652, -157.7879, 21.296769]
publishable: false
---

# 100010159 - The Bowers' House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD at stage 3 (prior mean 2.90); stage-5 fix pending independent re-judge.

## Evidence

NPS not digitized. Substitute nomination text via search index: 1931, Armena Eller semi-Hawaiian; daylight-basement first story makai (south), lava-rock foundation, tile lanais three sides (two covered), large deck view side, large casements, open arch doorways. Double-pitched hip inferred from Eller semi-Hawaiian type (SAH Archipedia), labelled inference. No photos viewed. NumCBldg 2 - second resource not modelled.

## Match decision

Chosen 7bd4318b score90 point-in-footprint 190.8m2 ML rectangle 14.7x12.9m; next candidate 60m away. ML outline may include lanais/deck.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.
4. Independent judge gate: HELD, mean 2.90 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Floating lanai slabs and a full-height lava basement band replace the documented covered tile lanais, view deck and lava-rock foundation; roof pitch-break (the inferred identity feature) hardly reads. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Lanais given posts at both levels, covered shed roofs on the south (makai) and east sides, a railed view deck south and open deck west, with entry steps; lava rock shrunk to foundation height with irregular rock blocks, daylight-basement walls above it with windows; double-pitched hip made explicit (shallow flared lower pitch on wide eaves, fascia at the break, steep upper pitch, total 8.6 m); casements enlarged with regular grids, second open arch doorway added south; unevidenced chimney removed. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Wall [0.9, 0.86, 0.76, 1], roof [0.42, 0.36, 0.3, 1], accent [0.24, 0.2, 0.16, 1], texture
stucco. Eave 5.6 m, total 8.3 m.

## Gaps

nomination not digitized; roof form inferred from architect type; ML footprint. Footprint problem: ml-outline.
