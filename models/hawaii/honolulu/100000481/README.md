---
nrhp_ref: 100000481
name: Barry, Mr. & Mrs. David Jr., House
state: hawaii
county: Honolulu
city: Honolulu
address: 3625 Diamond Head Rd.
gers_id: 34b3126c-8802-4b7a-bb18-35aa07ce7f1b
status: held
held_reason: "two pavilion footprints oversize vs stated plans; extent/levels approximate"
footprint_problem: too-big
lon: -157.80266788
lat: 21.256823779999998
eave_height_m: 5.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000481
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "two pavilion footprints oversize vs stated plans; extent/levels approximate"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "digitized-text+embedded-photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.80266788
  lat: 21.256823779999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001a097e65afb963c0dd8431d8c3413540294cce3fb0b963c0e6a1009bbd4135405f06088bafb963c0c04ea03eb84135403673edb0aeb963c08db2237abe4135401a097e65afb963c0dd8431d8c3413540
  bbox: [-157.8027648, 21.2567176, -157.8025746, 21.2568946]
publishable: false
---

# 100000481 - Barry, Mr. & Mrs. David Jr., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Materials status: Text PDF digitized with embedded photos 1-8 viewed; separate Photos PDF not digitized (placeholder PNG). Quality verdict HELD at stage 3 (prior mean 2.30); stage-5 fix pending independent re-judge.

## Evidence

Two 1-story Japanese-influenced pavilions, staggered ganko: Lower 26x32ft over carport (living/kitchen/lanai), Upper 22x34ft bedrooms with south engawa, irimoya double-pitched gable/hip roofs, wide 4ft eaves, grey-redwood vertical siding, shoji sliding panels, vaulted ceiling ~15ft. Photos 1-8 viewed.

## Match decision

Top 34b3126c (192m2, score35.5, 4.5m) = Lower Pavilion roof/lanai/carport oversize; second ec0cc67f (132m2, 6.9m NW, NE-SW axis) = Upper Pavilion (roof with 4ft eaves ~117m2). Both modelled; da2646f6 west (284m2) and ec8822c6 south (334m2) rejected as neighbouring houses. Flagged oversize/complex, two-GERS.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.
4. Independent judge gate: HELD, mean 2.30 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Oversized dark hip roofs over pale blank walls invert the photos: thin wide-eaved irimoya roofs over dark vertical siding with readable shoji/engawa. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Walls darkened to grey-redwood vertical siding, roofs lightened to pale shakes and rebuilt as true irimoya (hipped lower part, gabled upper with lattice-screen gable ends, shake ridge cap, 4 ft eaves with pale underside); shoji now pale paper panels with dark regular wood grids (nine full-height doors on the Upper engawa, lanai stacking panels with staggered picture windows on Lower south); carport is an open bay with pipe columns, CMU back wall, basalt retaining wall with true X-bracing and the east stair with slat screen; munamon gate added at the courtyard edge (placement approximate); engawa railing only at its east end per Section 7. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Eave 5.4 m, total 7.8 m (evidence in sculpt.py/README above).
Wall [0.72, 0.68, 0.6, 1], roof [0.3, 0.26, 0.22, 1], accent [0.2, 0.18, 0.16, 1], texture redwood.

## Gaps

Footprint problem: oversize. two pavilions, footprints oversize vs stated plans (eaves/lanai); stage-5 fix pending re-judge. Colours from photos/text as
noted; interior and non-modelled contributing/ancillary structures excluded
where stated in match decision.
