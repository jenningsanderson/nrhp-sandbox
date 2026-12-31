---
nrhp_ref: '84000660'
name: Ederington House
state: arkansas
county: bradley
city: Warren
address: 326 S. Main St.
gers_id: 9f4bccd3-ad27-4cd4-8ded-1233b6f5b55c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -92.06471104
lat: 33.6104625
eave_height_m: 7.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000660.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000660.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000660
sculpt: sculpt.py
anchor:
  lon: -92.06471104
  lat: 33.6104625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000771a1f1c220457c0c879ff1f27ce40408d199760270457c06f76b52627ce4040ec38d961270457c0f9ef66b224ce4040dbbfb2d2240457c0a6f10baf24ce4040707f89d3240457c05f4b7e7a22ce4040be4d7ff6230457c0cb8ba77922ce404088adeaf6230457c042942f6821ce4040477cddd8220457c01915826621ce40407d1c72d8220457c0a10cfa7722ce40406cf9371e220457c00c4d237722ce4040771a1f1c220457c0c879ff1f27ce4040
  bbox:
  - -92.0649037
  - 33.6103943
  - -92.0645819
  - 33.6105698
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000660 — Ederington House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

1926-27 two-and-a-half-storey Jacobethan/Arts-and-Crafts house by H. Ray Burks, large corner lot NW Main/Central, L-shaped plan kitchen wing rear, red brick, half-timbered stucco gable ends, cast-stone trim, red tile cross-gable roofs, three brick chimneys stone banding/terra-cotta pots, casement + double-hung windows each elevation. Front (east) cross gable at north corner stucco/half-timber above second floor, bargeboards, diamond attic window; projecting one-storey entrance porch arched three sides, plank door leaded glass, diamond leaded sidelights, cast-stone pilasters/panels, '326' plaque, urns on flat-roof coping; south arch to tile terrace full length, front chimney; south elevation arched French doors to one-storey solarium wing to rear, six casements second floor, three in stucco gable; north one-storey porte-cochere arched flat roof stone coping/urns, shed dormer, rear kitchen wing 2.5 storeys two-storey brick porch lattice/stucco sleeping porch, shed dormer + two chimneys rear slope. Photo viewed (east front, fence/gateposts 'E').

## Match decision

Chosen GERS 9f4bccd3-ad27-4cd4-8ded-1233b6f5b55c v4, score 24.3, dist 15.7 m, area 383.6 m2, sources OpenStreetMap, Microsoft ML Buildings. REJECTED nearest 80a6433b (score 30.3, 214.1 m2 south across Central Ave - funeral-home side). Chosen 9f4bccd3 score 24.3, dist 15.7 m, 383.6 m2 L-outline north of Central = NW corner Main/Central as documented, east front set back from Main, solarium/terrace SE. Identity_held, confidence moderate-high.
Anchor = footprint ring vertex-mean (-92.06471104, 33.61046250), never the NRHP point (-92.06461174199995, 33.61025322900008).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east v=north anchor-relative; main block x=-17.9..12 y=3.5..11.9, SE solarium/terrace x=-3..12 y=-7.5..3.5 one storey, east entrance porch, NE cross gable, porte-cochere north, chimneys/urns stage 3.
Heights eave 7.2 m / total 10.5 m inferred from storeys/photo proportion (Overture height: 5.7298078536987305). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 84000660 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/3.5/3/2.5 = 2.8
Verdict: HELD
Largest discrepancy: south-elevation window rows float in air west of the solarium wing (segment runs the full 30 m block length)
footprintProblem: complex

Red brick, red tile cross gables, three chimneys, east entrance porch, porte-cochere, dormer and urns capture much of the Jacobethan character, but the main block is an over-long blank slab, half-timbered stucco gable ends/diamond windows are absent in the single brick material, the solarium/terrace is a flat red-roofed box, and multiple south windows are detached from walls in the render. Identity_held (reassigned by convergence, score 24.3). Regression/detail: floating openings are the priority fix; chimneys/dormer present, no signage invented.
