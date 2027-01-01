---
nrhp_ref: '88002833'
name: Northern Pacific Passenger Depot
state: minnesota
county: becker
city: Detroit Lakes
address: Off US 10
gers_id: 30d090b8-8ae8-41a7-8957-c846f0a4d65e
gers_ids:
- 30d090b8-8ae8-41a7-8957-c846f0a4d65e
overture_version: 1
status: finished
held_reason: null
lon: -95.84600617
lat: 46.81981237
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002833.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002833.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002833
sculpt: sculpt.py
anchor:
  lon: -95.84600617
  lat: 46.81981237
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e162450d26f657c09c7f057af2684740bcc8a94228f657c0533d997ff46847400344c18c29f657c0ba0e7adbf1684740515d0a5927f657c02cd093d7ef6847408d47a98427f657c08b7ca87eef68474035dda11724f657c0bd0cb55cec6847401d56b8e523f657c0ab590cc3ec6847400734c7a821f657c04c9fc2b6ea684740de16766220f657c0aa115553ed68474024bd039722f657c038503b57ef684740e2b66c6322f657c0799bedc0ef684740e11d2ad725f657c0ef0797e9f2684740e162450d26f657c09c7f057af2684740
  bbox:
  - -95.846286
  - 46.8196629
  - -95.8457266
  - 46.8199615
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002833 — Northern Pacific Passenger Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1908 one-story Mission/Spanish Colonial Revival brick depot, 110x36 ft, raised rough-faced concrete-block foundation ~4ft to sills, stone belt course, egg-and-dart pilaster caps, diamond-pattern slate roof, 4-bay central section slightly wider/taller with gable roof + curvilinear gable projections/dormers with semicircular windows N+S, paired 2/2 windows with transoms, bow window, hip-roofed east canopy on 4 square brick columns, west hip bay with baggage doors. Photo viewed looking SW.

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0m, area 534.9m2, name 'Detroit Lakes', roof hipped. Footprint long axis NW-SE (~38m incl. canopy) vs documented 33.5m; frame rooted in footprint, sections subdivided along axis.
Anchor = footprint ring vertex-mean (-95.84600617, 46.81981237), never the NRHP point [-95.84611492699997, 46.81981513000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.9x14.1 m frame (u at -34°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 5.6 m / total 8.4 m from story count, nomination dimensions and photo proportion.
Palette wall [0.55, 0.3, 0.24, 1] roof [0.38, 0.42, 0.48, 1] accent [0.85, 0.8, 0.68, 1] texture brick, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88002833 Northern Pacific Passenger Depot

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 4.0/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: south bow window missing and curvilinear gable projections/dormers simplified to generic dormers; modelled length ~38.5 m vs documented 110 ft (33.5 m)
footprintProblem: none

Massing/roof: one-story long depot with taller/wider central gabled section, west hip bay and east hip canopy on four square columns matches Section 7/photos well. Openings/bays: paired central windows flanking entries, west baggage doors and east windows are correctly placed and regular; the three-sash bow window is omitted. Features: raised foundation band, belt course, canopy columns and N/S dormers present; egg-and-dart pilaster caps, diamond slate pattern and curvilinear gable profiles simplified, chimney undocumented. Materials/color: red brick, stone trim and blue-grey slate palette plausible. Footprint fit: point-in-footprint named match, longer than documented including canopy.

Regression/detail check: Stage-3 dormers/bands/columns preserve paired-window regularity; dormers are the right silhouette element (no spire/statue error), chimney is the only unevidenced addition.
