---
nrhp_ref: 100006350
name: Waimalu Shopping Center
state: hawaii
county: Honolulu
city: Waimalu
address: 98-020 Kamehameha Hwy.
gers_id: 09ad5ec0-1ee2-41ab-b0c2-fef947a513d2
status: held
held_reason: "nomination not digitized at NPS; form from substitute sources, bay/vault rhythm approximate"
footprint_problem: none
lon: -157.94991053333334
lat: 21.385792533333333
eave_height_m: 7.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006350
  materials_status: not-digitized-substitute
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.0, footprint_fit: 3.0}
  footprint_problem: none
  held_reason: "nomination not digitized at NPS; form from substitute sources, bay/vault rhythm approximate"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "not-digitized-substitute (no nomination photos)"
sculpt: sculpt.py
anchor:
  lon: -157.94991053333334
  lat: 21.385792533333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000d57954fc5fbe63c07dc96bcaba62354034b09f0f60be63c000dcd1a4b9623540d81d9c996abe63c040ba7dfbdf623540b2c3f3ad6abe63c0f9556fc3de623540642310af6bbe63c0ce829a6be2623540ba43d48e6cbe63c0e0a8cb18d5623540edaaf69f6bbe63c0b8d969b5d16235405b272ec76bbe63c0ef82d261cf623540bfd6a54668be63c07fde54a4c2623540360aa41f68be63c04835ecf7c4623540f54bc45b67be63c01a19e42ec2623540f887d28367be63c003c9e0cdbf6235406300f26f61be63c0cdd13eb1a96235404574194861be63c00da1ef13ac623540250bf37960be63c04a97fe25a9623540b49a649a5fbe63c03771cd78b6623540972595845fbe63c09c4aabc6b7623540970e8c725fbe63c0fbc275d6b8623540d57954fc5fbe63c07dc96bcaba623540
  bbox: [-157.9507517, 21.3853935, -157.9491513, 21.3862674]
publishable: false
---

# 100006350 - Waimalu Shopping Center

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 3,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict HELD at stage 3 (prior mean 2.80); stage-5 fix pending independent re-judge.

## Evidence

NPS Text/Photos not digitized (1965-byte placeholder). Substitute: two increments (1959,1962) each 12 bays, two-story concrete/CMU, shops below apartments above, precast concrete barrel-vault roofs, corrugated-metal scalloped barrel canopy echoing vaults, open concrete-tile/breeze-block screen + horizontal metal grills at second floor (Historic Hawaii / Sato context study / DLNR comment letters, searched 2026-12-30). No nomination photos viewed.

## Match decision

Chosen 09ad5ec0 score90 point-in-footprint, 5233m2 retail, 2 floors - the whole center. No competing candidate. Footprint includes both increments + east annex; modelled as one long bar + annex.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.
4. Independent judge gate: HELD, mean 2.80 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Gable-prism sawtooth roof and solid teal screen band replace precast barrel vaults and open breeze-block second-floor screen; nomination is not digitized, so form rests on substitutes. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Vaults rebuilt as true curved barrel profiles per bay for both 12-bay increments (second increment a touch higher, expansion-joint pier between, barrel vaults over the east annex too); canopy is now a continuous scalloped barrel echo on posts; solid teal band replaced by an open light breeze-block screen (staggered blocks with gaps, horizontal grills) over a recessed dark apartment-window band; storefront glazing and entries cleared below the canopy; rear apartment windows regularised. All rhythm remains approximate until nomination/substitute photos are obtained. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Wall [0.88, 0.85, 0.78, 1], roof [0.72, 0.7, 0.66, 1], accent [0.16, 0.3, 0.34, 1], texture
stucco. Eave 7.0 m, total 8.6 m.

## Gaps

nomination not digitized at NPS; form from substitute sources; bay/vault rhythm approximate. Footprint problem: merged-complex.
