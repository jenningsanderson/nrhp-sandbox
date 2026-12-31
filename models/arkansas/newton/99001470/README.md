---
nrhp_ref: '99001470'
name: May Farmstead
state: arkansas
county: newton
city: Bass
address: 3 mi. NE of Bass on Cave Cr.
gers_id: 45a980ce-942c-485f-9ff6-27453d05a03c
overture_version: 4
status: finished
held_reason: null
lon: -92.976772
lat: 35.937557
eave_height_m: 5.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001470
sculpt: sculpt.py
anchor:
  lon: -92.976772
  lat: 35.937557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015191d90843e57c064a593b602f841405d9d0887833e57c06b1217dbfff74140edb94c4d823e57c0d0bde20401f841406f95cc56833e57c0c8505fe003f8414015191d90843e57c064a593b602f84140
  bbox:
  - -92.976841
  - 35.9374956
  - -92.976703
  - 35.9376183
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001470 — May Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

c.1880 Ozark vernacular single-pen hand-hewn log house extended c.1910 to double-pen, logs clad in painted clapboard, native limestone foundation, corrugated metal side-gabled roof extending over front porch and kitchen addition, one native limestone end-wall chimney on east. Front/southeastern elevation: full-facade porch under shed extension of roof on eight hand-chamfered posts, two original four-pane doors approx five feet from each end, four 4/4 double-hung windows placed each side of doors. Southwestern gable: three 4/4 windows lower, two four-pane pocket windows upper. Rear/northwestern: three pocket windows and door near northeast corner. Northeastern: pocket window left of chimney lower, two 4/4 windows either side of chimney upper. Contributing barn 200 ft NE and spring house 100 ft SW not modelled. Section 7 text read; Photos PDF placeholder.

## Match decision

Chosen score 56.5, dist 13.5 m, polygon-overlap, area 87 m2, margin 26.5 over 306 m2 barn candidate NE (matches documented barn 200 ft NE). Farmstead complex: house only modelled. Footprint long axis NW-SE vs text front southeastern/side southwestern compass - rotation discrepancy flagged, porch on southwest-facing long side.
Chosen GERS `45a980ce-942c-485f-9ff6-27453d05a03c` v4, score 56.5, dist 13.5 m,
area 87 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.9767720, 35.9375570), never the NRHP point
(-92.97689060299899, 35.937700350626535).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.2×7.8 m frame (u at -59.4°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 5.0 m / total 7.2 m. Eave 5.0 m/ridge 7.2 m from two-storey double-pen form; Overture height 5.07 m corroborates eave.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - newton/99001470

Scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: compass/footprint rotation discrepancy - footprint long axis is NW-SE while text calls the porch elevation southeastern; porch placed on the southwest-facing long side, and barn/spring house of the farmstead are not modelled (house only)
footprintProblem: none

Massing/roof: double-pen log house form, side-gabled corrugated metal roof extending over front porch, end-wall limestone chimney - matches text. Openings: two four-pane doors near each end with four 4/4 windows between/beside, gable-end lower/upper pocket windows, rear pocket windows and door - counts close to Section 7. Features: full-facade porch on eight posts under shed roof extension, foundation band, large chimney. Materials: painted clapboard over logs, light metal roof, limestone accent. Footprint: score 56.5, 87 m2, barn candidate NE rightly rejected (documented barn 200 ft NE). Regression/detail: windows regular, porch posts/chimney silhouette correct, no invented dormers/signage.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
