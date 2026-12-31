---
nrhp_ref: 01001190
name: Blankinship Motor Company Building
state: arkansas
county: bradley
city: Warren
address: 120 E. Cypress St.
gers_id: 36c61c43-5685-46b6-b0be-6baa8a9217f8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.06450455
lat: 33.614141
eave_height_m: 7.5
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001190
sculpt: sculpt.py
anchor:
  lon: -92.06450455
  lat: 33.614141
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e814e467230457c05469d5f896ce40402c5ed1521e0457c0dcf0bbe996ce4040d3437e471e0457c0a7b8605fa1ce40408ffa905c230457c01f317a6ea1ce4040e814e467230457c05469d5f896ce4040
  bbox:
  - -92.064661
  - 33.6139805
  - -92.0643481
  - 33.6143015
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001190 — Blankinship Motor Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; photos in Text PDF viewed; Mapillary none in Warren)

1940 simplified Art Moderne auto sales/service building by H. Ray Burks, SW corner Cypress/Myrtle. North two-storey buff-brick showroom: double-leaf entry flanked by full-length stationary windows and single doors, second-storey groups of 4-beside-4 metal casements between concrete bands, full-length cantilevered pressed-tin canopy, concrete coping/parapet, flat roof. South red-brick repair shop with brick pilasters, barrel-vault roof behind stepped parapet, east five bays with three large multi-pane windows and two garage doors, south central drive flanked by windows with 6-beside-6 casements above; 1960s flat-roof west addition, light blonde brick, ten multi-pane windows on west alley elevation. Nomination photo of north showroom viewed in Text PDF.

## Match decision

Chosen GERS 36c61c43-5685-46b6-b0be-6baa8a9217f8 v2, score 90.0, dist 0.0 m, area 1014.7 m2, sources OpenStreetMap. point-in-footprint, margin 74.5 over 2312.5 m2 neighbour east across Myrtle; 28.8x35.4 m rectangle = showroom north + repair shop south + west addition in one OSM footprint. Identity high.
Anchor = footprint ring vertex-mean (-92.06450455, 33.61414100), never the NRHP point (-92.06445122499997, 33.61413923300006).
Note: statewide arkansas-matches.json had no candidates for most Bradley refs (Overture part-43 not yet fetched by coordinator); candidates here were extracted by this tranche from the same Overture 2026-12-16.0 release, part-00043, Bradley envelope only, into cache-bradley (southern refs 03001454/07000956 from existing part-42 candidates).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: porch/tower/chimneys/bands/signage as documented; lettering not modelled (Stage 3).

u=east, v=north; showroom v=5..17.7 two storeys, repair shop v=-17.7..5 one storey barrel vault (approximated by shallow gable), canopy/bands/pilasters/garage doors stage 3. Buff showroom vs red repair brick not separable in single wall material - buff chosen, flagged.
Heights eave 7.5 m / total 7.9 m inferred from storeys/photo proportion (Overture height: None). Palette from materials list/photo; colours not stated in text are inference. Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm. Mapillary: searched Warren (0 panoramas within 400-500 m), not used.

## Judge reviews

# Judge review — 01001190 (Bradley County, Arkansas)

Independent judge (not the sculptor), stage-3 candidate compared with nomination
Section 7 and nomination photos in cache-bradley (Photos PDFs not digitized).
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.5/3.5/3.5/2.5/5 = 3.6
Verdict: HELD
Largest discrepancy: single buff wall material erases the documented buff showroom / red-brick repair shop / blonde west-addition colour split
footprintProblem: none

North two-storey showroom, canopy, concrete bands, grouped upper casements and full-length ground windows read well against the nomination photo; south repair-shop massing, east garage doors/windows and south drive are present. But the barrel vault is only a shallow gable, the 1960s west addition is not separated in massing or flat roof, east doors overlap/crowd at t=0.50-0.55, and one buff brick material is used throughout. Regression/detail: openings are regular, no invented signage lettering; pilasters present, stepped parapet weak.
