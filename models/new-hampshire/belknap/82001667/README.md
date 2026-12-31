---
nrhp_ref: 82001667
name: Laconia Passenger Station
state: new-hampshire
county: belknap
city: Laconia
address: Veterans Sq.
gers_id: 6ce83cc0-e197-4e96-be16-acfe084c8ca1
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; complex footprint includes platform canopy: canopy dominates
  composition, tower roof plain cone vs 8-faceted modified hip (JUDGE stage-6 re-judge)'
lon: -71.47186907999999
lat: 43.52906196
eave_height_m: 5.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001667.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001667.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001667
sculpt: sculpt.py
anchor:
  lon: -71.47186907999999
  lat: 43.52906196
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000a0c4e74e30de51c05573147bc3c345403921191733de51c0adcc4a49c5c34540cbc80f4b39de51c005148f30b1c345407344639236de51c0a6b5696cafc34540a355d22f36de51c029d604acb0c3454074a6bf4d35de51c08ca9aa86b3c345405c36df2d35de51c00fb6d8edb3c34540324404d234de51c00fb6d8edb3c345401573107434de51c05caf44fbb3c3454074081c0934de51c04ace893db4c345400339cda733de51c027de019eb4c345405de0f25833de51c0869e831db5c3454087037c1233de51c09d989aa9b5c34540f2fe89db32de51c008910c39b6c34540939a2ca432de51c04938e3eab6c34540e787b60831de51c0f6251b0fb6c34540a0adde3c30de51c03ce0151cb9c34540b7007ed731de51c00c70e6fcb9c34540e1f5f46c31de51c011418b5bbbc345408dc9874531de51c0db6f48febbc345402e933c3231de51c03a5edca1bcc34540edd1c03431de51c09f515f3bbdc345406a66d24b31de51c00445e2d4bdc345404c4d277e31de51c05d00755ebec34540998baec131de51c05d8aabcabec34540a0c4e74e30de51c05573147bc3c34540
  bbox:
  - -71.4722469
  - 43.528791
  - -71.4716942
  - 43.5294582
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; complex footprint includes platform canopy: canopy
    dominates composition, tower roof plain cone vs 8-faceted modified hip (JUDGE
    stage-6 re-judge)'
  sculptor_agent: 91abef9a-2b42-41ac-b9f7-b2bf939eaa31
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001667 — Laconia Passenger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1892 Romanesque Revival granite station ~100x40ft: central 3-story rotunda/tower, two apse-like ancillary wings NE/SW, SE porte-cochere with T-gable, long broad hip-roofed platform canopy NW; rusticated light-gray granite, red sandstone trim; 8-faceted modified hip tower roof with finial, paired windows below roofline, slit apertures at beveled corners, rounded hip wing roofs, tall stone chimney NE tower wall. Photo 1 from south viewed. Footprint includes canopy/platform.

## Match decision

CONFIDENT exact-name candidate 6ce83cc0 score57.5 dist7.5m area1427m2 incl. canopy; named alternatives (post office/clinic) rejected.
Anchor = footprint ring vertex-mean (-71.47186907999999, 43.52906196), never the NRHP point
(-71.47201902399996, 43.529378576000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 66°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/belfry/steps as documented;
   lettering/sign text not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): rotunda rebuilt as octagonal granite mass with 8-faceted cone roof, curved cylindrical apse wing ends with apse windows, paired tower windows below roofline and slit apertures at beveled corners, red-sandstone trim bands/watertable/canopy fascia (glass dark), porte-cochere T cross-gable with arch opening and sandstone arch band, platform canopy reduced with thicker posts. Footprint still includes canopy/platform.

6. Stage-6 fix (`rounds/stage-6.gltf` = candidate): porte-cochere centred on rotunda axis (u=12, was offset at u=3) with drive slab and entrance door on axis; platform canopy shortened (43 m to 34 m), narrowed, lowered, thicker posts, end fascia, and grounded on a platform slab. Footprint still includes canopy/platform.

Heights eave 5.5 m / total 16.0 m. Eave 5.5 (wings)/total 16.0m tower; nomination rotunda interior ~50ft to ceiling peak.
Gaps/inference flagged in match decision; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001667 Laconia Passenger Station
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Rebuild rotunda/apse wings as curved granite masses with paired/slit tower windows and red sandstone trim.
footprintProblem: complex
Central tower, side wings, porte-cochere and long platform canopy are present, but canopy is an oversized flat hip on thin posts.
Very few openings: no paired tower windows, slit apertures, apse windows or porte-cochere arch detail.
Finial and chimney present; rusticated granite/red sandstone contrast and T-gable porte-cochere are missing.
Exact-name footprint includes canopy/platform, inflating fit; complex outline only partly translated to building mass.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Centre porte-cochere on rotunda and reduce/ground the long platform canopy within the complex footprint.
footprintProblem: complex
Octagonal rotunda, cylindrical apse ends, paired tower windows, slit apertures, red-sandstone trim and T-gable porte-cochere are substantial gains with regular arched openings. Canopy still dominates the render, porte-cochere is offset from the rotunda axis, and footprint includes canopy/platform. Improvement from prior mean 2.80, still below bar.

## Re-judge after stage 6
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Platform canopy still dominates the composition and tower roof reads as a plain cone, not an 8-faceted modified hip; verify canopy extent against footprint/photo.
footprintProblem: complex
Porte-cochere is now centred on the rotunda axis with drive slab and axial door, and the shortened/narrowed/lowered canopy on thicker posts with platform slab is better grounded; arched openings remain regular, no regression vs stage 3. Canopy mass still overwhelms the granite rotunda/apse wings in render and footprint includes canopy/platform. Improvement from stage-5 mean 3.20, still below bar.
