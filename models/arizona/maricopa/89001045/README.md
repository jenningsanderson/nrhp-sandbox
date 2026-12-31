---
nrhp_ref: '89001045'
name: Wrigley, William, Jr., Winter Cottage
state: arizona
county: maricopa
city: Phoenix
address: 2501 E. Telawa Trail
gers_id: 84db7505-74e5-4f41-93c9-ea5b235d4576
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.02678764
lat: 33.52280536
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001045
sculpt: sculpt.py
anchor:
  lon: -112.02678764
  lat: 33.52280536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002a0000005cdd561fb4015cc0d62f229bf5c2404026c45c52b5015cc02d0d5762f9c2404042d19739b8015cc088d459d2f6c24040ba7dfbdfb6015cc078335992f2c240405b441493b7015cc096c2cdf3f1c24040e42abb05b7015cc0de605e36f0c2404060b994a9b8015cc0e59997c3eec24040ae56dc6eb8015cc092b5e10beec2404071d9322aba015cc0edf2ad0febc240400c87ef0eba015cc0d582cdefeac24040d03d9061ba015cc00bb03495eac2404035bee5a0ba015cc0c94adddfeac240401743de17bc015cc02b792b01e7c240407c22f4d8bb015cc03122f6aee6c24040bd6a0a09bd015cc0e534fa87e3c240401ca1551cbd015cc0dfa5d425e3c2404070719efbbc015cc021dd19b7e2c24040e17437f4bb015cc0e0ab0c99e1c24040a054fb74bc015cc0cfa2772ae0c240403b641415bb015cc011983dbfdec24040c433b275ba015cc0bdc1bc6ce0c24040723b8fe5b8015cc01ad2f24de4c24040906b43c5b8015cc03819b03fe4c24040ef7618eeb7015cc0ef32688de6c24040a27dace0b7015cc0fb3c4679e6c24040afe9e687b6015cc018080264e8c2404085251e50b6015cc07dcd72d9e8c2404009f6042eb4015cc07c235faeeac240400f71bdb7b3015cc05f9a22c0e9c24040fe7b9521b3015cc0bebc00fbe8c24040b7b8c667b2015cc059f78f85e8c24040101bd1e2b1015cc02412e04fe8c24040f87cde9eb1015cc058bd0d7bebc24040bd642d4fb1015cc02e3e6079ebc24040827a8e23b1015cc0690822e6edc240407cbaba63b1015cc0ebcc98ddeec24040bdd75aa9b1015cc05c261eabefc2404023ff27dab0015cc02683ed71f0c2404004b23275b2015cc02f336c94f5c24040cef7f829b3015cc0c43afa04f5c24040692fec7ab3015cc08ef3ed13f6c240405cdd561fb4015cc0d62f229bf5c24040
  bbox:
  - -112.0271674
  - 33.5224227
  - -112.0264192
  - 33.5232356
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001045 — Wrigley, William, Jr., Winter Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings),
`stage-3.gltf` (+refinement), `stage-5.gltf` (judge fix, = candidate). Status held: awaiting independent
judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Wrigley Winter Cottage/Mansion: two main stories (basement third at rear), Spanish Colonial/Monterey stucco, shallow hip terra-cotta tile roofs, central entry rotunda with classical surround and balcony above, two-story wings angled east/west, one-story wings, arched first-story and rectangular second-story windows, second-story loggia on Ionic columns at rear, arcade at lower east garage. Photos 1-3 viewed. Footprint merged with terraces/arcades; shrunk to mansion ranges.

## Match decision

Chosen GERS `84db7505-74e5-4f41-93c9-ea5b235d4576` v2, score 39.9, dist 0.1 m,
area 2464.4 m², sources OpenStreetMap, Microsoft ML Buildings.
score 39.9 dist 0.1m but area 2464m2 merged hillside/terraces; identity_held merged, model shrunk toward NRHP point within footprint bbox. Anchor = footprint ring vertex-mean (-112.026788, 33.522805),
never the NRHP point (-112.02670741299994, 33.522749504000046).

## Model / stages / palette / heights

1. Massing: explicit ranges in `sculpt.py` RANGES rooted in the footprint
   frame (u at 28°), true roof forms per range, intersecting where
   ranges meet; merged/oversize footprints shrunk as noted above.
2. Openings: flat dark strip-panels (accent [0.1, 0.14, 0.18, 1]) proud of modelled wall
   planes with pale trim backing, sub-panels ≤1.1 m, dense regular rhythm on
   primary and secondary elevations, no door/window overlap.
3. Refinement: documented porches/arcades as open colonnades, bands, steps,
   chimneys/dormers/signage only where documented (sign panels blank pale).

5. Judge fix (stage-5): central entry rotunda as full-height cylinder with conical tile cap and arched entry/balcony, wings stepped in plan to read as angled east/west wings instead of one straight bar. Wall colour encoded via `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` so the wall material carries `baseColorFactor` = WALL.

Wall [0.93, 0.89, 0.82, 1] texture `stucco`, roof [0.62, 0.3, 0.2, 1], accent dark glass
only. Heights eave 7.6 m / total 10.2 m from nomination
stories/form and photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow the documented rhythm. Mapillary
not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 89001045 (Arizona tranche az8-11, Maricopa)

Independent judge (did not sculpt). Evidence: nomination Section 7/desc cache-az8-11, Photos sheets in cache-az8-11/img, renders/sheets where present, README palette/match, sculpt.py RANGES/OPENINGS/EXTRAS, candidate.gltf materials.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3; identity caps applied for assumptive/offset/merged/complex matches.

Scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: straight shrunk ranges in a 2464 m2 terrace-merged footprint replace angled wings and circular entry rotunda
footprintProblem: merged

## Critique
Spanish Colonial/Monterey stucco, shallow hip tile roofs, arched first/rectangular second openings, balcony and rear loggia extras are documented choices. Centre is a square hip block, not rotunda; wings do not angle. Wall baseColorFactor absent, pale texture suits white stucco; tile roof colour present.

## Regression / detail check
Openings in sculpt.py are regular repeated panels with consistent widths/heights and no door/window overlap in code; dark X forms in renders are panel triangulation, not irregular window shapes, so no window-regularity regression. Silhouette details checked against Section 7/photos (porch/turret/parapet/chimney/dormer/signage as applicable above); blank sign panels carry no invented lettering. No complexity added without evidence beyond the generic porch/band extras noted. Wall material in candidate.gltf has baseColorTexture with NO baseColorFactor in every tranche model, so README wall palette is not carried as a tint - scored under materials above.

## Re-judge — stage-5 (separate re-judge, az8-11)
Evidence: cache-az8-11 Section 7/desc + Photos sheets, stage-5 render vs stage-3, candidate.gltf == rounds/stage-5.gltf (hash-verified), wall baseColorFactor now encoded in stage-5 materials. Categories massing/roof, openings/bays, features, materials/color, footprint fit. Pass mean>=3.5, none<3, footprint>=3; identity caps applied.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: model shrunk/stepped inside 2464 m2 terrace-merged footprint; angled wings only approximated by stepped ranges
footprintProblem: merged

Stage-5: full-height central rotunda cylinder with conical tile cap, arched entry/balcony and stepped angled wings replace square centre/straight bar of stage-3; wall factor [0.93,0.89,0.82] stucco with tile roofs encoded. Openings regular. Merged-footprint cap unchanged.
Regression/detail: stage-5 additions are evidence-based (no invented signage lettering; blank panels removed/medallions only where documented); window/opening panels remain regular in code/render, triangular facets are triangulation, not irregular openings; silhouette details (turret/rotunda/parapet/chimney/dormer/arcade) checked against Section 7/photos above.
