---
nrhp_ref: '93000745'
name: First Church of Christ Scientist
state: arizona
county: maricopa
city: Phoenix
address: 924 N. First St.
gers_id: 7944a16e-7a0c-469d-a539-3178f6e65732
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0729661
lat: 33.45838282
eave_height_m: 7.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000745
sculpt: sculpt.py
anchor:
  lon: -112.0729661
  lat: 33.45838282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000020000000f5fcc45cad045cc0ac973a23a5ba4040337271afa7045cc01ddd5218a5ba40409eb29aaea7045cc05d9896a2a6ba40408154d4aaa7045cc0a204a2ccabba4040df9e8c96a8045cc0cc834fceabba404009ed8b3aa9045cc0f502fdcfabba40403e8d203aa9045cc0ddd49bacacba404092a52089a8045cc060c724c8adba4040cd30ff32a9045cc006346cefaeba4040a3247f8ba9045cc06b27ef88afba40408b55dee9a9045cc05ed5592db0ba404044eb973eaa045cc01dcc26c0b0ba4040a982f68faa045cc0f304c24eb1ba4040ae282504ab045cc0e1e18794b0ba4040021077f5aa045cc0706e5d7bb0ba4040432d173bab045cc01de6cb0bb0ba4040319177b3ab045cc0a068c306b0ba4040550b36bfab045cc047938b31b0ba404037d8e5a5ac045cc047938b31b0ba404037d8e5a5ac045cc0e728f686b1ba4040544a1982ad045cc0e728f686b1ba40409b6ca8bdad045cc0e728f686b1ba404006aa3583ae045cc07be8cc87b1ba404065c97784ae045cc06207df45a9ba4040951f0258ae045cc0f798a322a9ba4040ca32c4b1ae045cc00f23298ea8ba404078c4d78dad045cc0c9d8bfa1a6ba4040c5330d2fad045cc0ec0ac73da7ba4040d185a28aac045cc0c28b193ca7ba40409ce50d8bac045cc08dee2076a6ba4040603dee5bad045cc0b76dce77a6ba4040f5fcc45cad045cc0ac973a23a5ba4040
  bbox:
  - -112.0731625
  - 33.4581633
  - -112.0727336
  - 33.4585428
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000745 — First Church of Christ Scientist

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1925 Neo-Classical Revival stucco brick, 115x70ft, 1-2 story, hip rolled-asphalt roof hidden by corniced parapet, angled entry facade, symmetrical 3-part facade, stepped corbelled parapet, recessed central bay with 3 tall round arches to arcaded portico + paired doors, rear classroom addition. Photo 1 viewed.

## Match decision

Chosen GERS `7944a16e-7a0c-469d-a539-3178f6e65732` v2, score 90.0, dist 0.0 m,
area 1324.8 m². point-in-footprint but 1324.8m2 merged complex; main block shrunk toward NRHP point (NE), west/south low ranges = classroom/additions in footprint; identity_held merged.
Anchor = footprint ring vertex-mean (-112.0729661, 33.45838282), never the NRHP point
(-112.07286316899996, 33.45845776800007). Mapillary not used — NPS text/photos
sufficient for form; identity uncertainty, where flagged, is recorded above.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on Phoenix-grid axes (u=east, v=north),
   roof forms per nomination; merged/oversize footprints shrunk to documented
   dimensions toward the NRHP point, bbox inside footprint.
2. Openings: flat dark strip-panels (sub-panels ≤1.1 m) proud of modelled wall
   planes with pale trim backing, dense regular rhythm on primary and secondary
   elevations; infilled openings as pale panels; no door/window overlap.
3. Refinement: bands/cornices, documented porches/porticos as open colonnades,
   towers/dormers/chimneys/signage only where documented (blank pale sign
   panels, no lettering).

Palette WALL [0.88, 0.85, 0.78, 1] / ROOF [0.45, 0.44, 0.42, 1] / dark glass accent, texture
`stucco`, from documented materials in evidence above. Heights eave
7.8 m / total 9.4 m from nomination stories/dimensions and
photo proportion. Gaps/inference: awaiting judge; identity_held merged footprint, angled facade approximated by north arcade + stepped parapet; unseen elevations follow the
documented rhythm.

5. Stage 5 (fix round, addressing judge's largest discrepancy): Merged-campus reallocation: main block enlarged to documented 21.0 m (70 ft) wide x 33 m deep toward 115 ft, west classroom range shrunk/lowered and south range removed (non-historic merged fabric), north facade made symmetrical 3-part (central 3 arches + recessed arcaded portico centred, flanking windows, centred stepped parapet), angled entry-facade wing walls added flanking the portico within footprint. Wall colour: `write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)`; verified no-arg run writes candidate.gltf with wall `baseColorFactor` == WALL, saved as `rounds/stage-5.gltf`. Regression check vs stage 3: openings remain regular panels, no complexity without evidence.

## Judge reviews

Awaiting independent judge.
