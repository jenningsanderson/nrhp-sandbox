---
nrhp_ref: '75000375'
name: Bailey House
state: arkansas
county: bradley
city: Warren
address: 302 Chestnut St.
gers_id: 046601be-2f55-4bbc-b6b5-e31795c7e842
overture_version: 1
status: finished
held_reason: null
lon: -92.06214702
lat: 33.61601043
eave_height_m: 7.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000375
sculpt: sculpt.py
anchor:
  lon: -92.06214702
  lat: 33.61601043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e65df580f90357c061ff756edace4040f17edc7ef90357c0cb3967fadbce4040a99b3006fb0357c048b76fffdbce404008bb7207fb0357c0bae81a1cdbce4040f61ed37ffb0357c0e367c81ddbce4040dfdc0484fb0357c05c902dcbd7ce4040f178a40bfb0357c0321180c9d7ce4040bbd80f0cfb0357c08cb8a57ad7ce404003bcbb84f90357c00f3b9d75d7ce4040395c5084f90357c0f14f04ccd7ce404069e388b5f80357c0321180c9d7ce404016e52db2f80357c0a2c0f16bdace4040e65df580f90357c061ff756edace4040
  bbox:
  - -92.0622263
  - 33.6159503
  - -92.0620542
  - 33.6160888
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000375 — Bailey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

Late-19th-c. 2.5-storey white clapboard frame house, brick foundation, two facades south+east meeting at SE corner, dominant two-storey angular porch at SE corner (three bays each storey, turned balusters/posts, spindlework below, bargeboard above, brackets), four entries off porch with coloured-glass doors/transoms, octagonal coloured-glass window ground floor and tall arched window above between entries, triangular dormer in sloping octagonal porch roof rising to octagonal cupola with conical roof on eight turned columns, cross-gabled main roof, flat roof rear/west 1973 two-storey addition, one-storey east window bay with bell-cast roof, two-storey three-sided north bay with six windows and sunburst gable, sunburst gable ends south/east with double windows. Ceilings 11 ft + 10 ft. Photo viewed.

## Match decision

Chosen GERS 046601be-2f55-4bbc-b6b5-e31795c7e842 v1, score 36.2, dist 3.8 m, area 202.3 m2, sources OpenStreetMap. score 36.2, dist 3.8 m, margin 7.2 over 127.2 m2 neighbour west; OSM outline 15.9x15.3 m with north bay projection matches house+porch+bays. Identity moderate-high; margin modest, flagged.
Anchor = footprint ring vertex-mean (-92.06214702, 33.61601043), never the NRHP point (-92.06217903799995, 33.615916810000044).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east v=north; main block x=-7.3..4 y=-6.6..5.7 cross-gable, SE porch x=4..8.6 y=-6.6..3.4 two storeys with octagonal/conical cupola, north bay, east bay window stage 3. Coloured glass as accent.
Heights eave 7.0 m / total 12.5 m inferred from storeys/photo proportion (Overture height: None). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 75000375 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.5/3/3.5/4/3.5 = 3.5
Verdict: PASS
Largest discrepancy: dominant SE porch is rectangular, not the documented two-storey angular/octagonal porch, and the octagonal coloured-glass window is missing
footprintProblem: none

White clapboard massing, cross gables, two-storey porch with rails/posts, porch-roof dormer and octagonal cupola with conical roof give the correct recognisable silhouette from the east photo. North bay is a full-width block rather than a three-sided bay, east bell-cast bay and sunburst gables are absent, only two of four porch entries are modelled, coloured glass is not shown, and a chimney is added without textual support. Regression/detail: windows regular; cupola is present (not a spire) but porch geometry is the main simplification.
