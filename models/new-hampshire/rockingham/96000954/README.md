---
nrhp_ref: 96000954
name: Portsmouth Cottage Hospital
state: new-hampshire
county: rockingham
city: Portsmouth
address: Junkins Ave., S side of South Mill Pond
gers_id: 49de3f1b-1070-45b1-ae2b-b548534a70e7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -70.75432358947369
lat: 43.070758563157895
eave_height_m: 11.0
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000954
sculpt: sculpt.py
anchor:
  lon: -70.75432358947369
  lat: 43.070758563157895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000d2e5289b4db051c0e77283a10e89454020555e3c4db051c07106da780b894540187d056946b051c0c42c0f2d0d8945408fb0034246b051c089d2dee00b8945400c795ff044b051c0416898350c894540cbe5f51645b051c0be83447f0d89454061f3bbfa42b051c0edbf29070e89454096653ed642b051c03b1bf2cf0c894540c15d51a541b051c02335481c0d8945402ccc8cc841b051c0dbde6e490e894540731fca6141b051c0e11170630e894540bb8674d341b051c0f72d292d1289454040f67af747b051c04b32bca310894540b169a51048b051c0b686527b11894540d50eda0649b051c045e5153e11894540f85a86ee48b051c0aa0ce36e10894540f8f829334ab051c0da345b1e108945402d82b5204ab051c08d83a6800f894540d2e5289b4db051c0e77283a10e894540
  bbox:
  - -70.7547367
  - 43.0706626
  - -70.7539906
  - 43.0708672
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000954 — Portsmouth Cottage Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1895/1921/1925 3-story brick Georgian Revival, 5-bay central block, short 3-story 3-bay connectors, 5x2-bay pavilions, all slate hip roofs, octagonal domed cupola on central ridge, square brick elevator tower pyramidal hip on east connector front, east-end and south 3-story solarium projections (glass upper), brick quoins painted light, limestone drip course, arched first-story panels, 6/6 sash, 1925 flat-roof Ionic entry porch north, pedimented Doric rear porch. Photo 1 north/west viewed.

## Match decision (confident)

Chosen GERS `49de3f1b-1070-45b1-ae2b-b548534a70e7` v2, score 90.0, dist 0.0 m,
area 791.0 m². Top candidate score 90.0 point-in-footprint, 791.0m2, 60.7m long bar. REJECTED City Hall/Police candidates east (1928/1934/1962 municipal buildings named separate). Power House/boiler house south not in footprint, flagged not modelled. Elevator tower modelled flush on east connector front as footprint shows no protrusion there; north protrusion u-9.5..-4.6 is entry porch.
Anchor = footprint ring vertex-mean (-70.75432358947369, 43.070758563157895), never the NRHP point
(-70.75414462599997, 43.070743864000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 8°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps and documented detail;
   lettering not modelled.

Heights eave 11.0 m / total 13.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): Flat bar broken into projecting central block/pavilions with recessed, lower connectors; 5-3-5-3-5 grouped fenestration on each segment face; solariums rebuilt glass upper stories with mullions (south + east-end wrap, second south brick block removed); cupola/elevator tower lowered, total height now 14.8m incl. cupola.

## Judge reviews

# Judge review — 96000954 Portsmouth Cottage Hospital
Judge agent: 8747b610-6435-4fc4-a684-32b6f9d18342
Scores: M/O/F/Mat/FP = 3/3/3/4/3 = 3.2
Final scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Break the flat 58m bar into projecting central block/pavilions with recessed connectors, and rebuild the east-end solarium as a glass upper-story projection at the east end (not a second south brick block).
footprintProblem: complex
Central block, connectors and pavilions are all modelled at one depth and eave height, so the documented projecting/recessed Georgian Revival composition in Photo 1 is lost; quoin strips only fake the segmentation.
Uniform 20-bay fenestration across the whole bar ignores the 5-3-5-3-5 bay grouping, and both solariums are brick-walled with sparse windows instead of glass-enclosed upper stories.
Octagonal domed cupola, pyramidal elevator tower, Ionic entry porch, drip course and light quoins are present, but cupola/tower rise well above the declared 13.6m total.
Brick walls, slate hip roofs and light trim match the nomination; arched first-story openings are a good detail.
Point-in-footprint match is confident, but south solarium projections and the flat bar only approximately follow the 791m2 footprint's bumps and recesses.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Rebalance the essentially symmetrical composition (connectors 5 m vs 12 m), make the east solarium a substantial wing inside the footprint instead of a 1.8 m wrap spilling past it, and model the second south projection (u 18.8..24.8).
footprintProblem: complex
Improvement vs prior 3.20: projecting central block/pavilions with recessed lower connectors, 5-3-5-3-5 grouped fenestration, glass solarium upper stories with mullions, cupola/tower lowered.
Partial regression: east-end wrap spills outside the footprint and asymmetry was introduced; full-height quoin strips still fake segmentation.
