---
nrhp_ref: '72000290'
name: Hale-Byrnes House
state: delaware
county: new_castle
city: Stanton
address: Corner of DE 7 and 4
gers_id: b328ddaf-da28-40a4-99eb-762b94883336
overture_version: 2
status: finished
lon: -75.650500525
lat: 39.70131335
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000290
anchor:
  lon: -75.650500525
  lat: 39.70131335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008a88ac7fa1e952c0b8883952c7d943400c1c7519a3e952c00c73277dc6d94340833b061aa2e952c0d2f654f3c1d94340cc07a980a0e952c07f0c67c8c2d943408a88ac7fa1e952c0b8883952c7d94340
  bbox:
  - -75.6505798
  - 39.7012314
  - -75.6504213
  - 39.7013953
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000290 — Hale-Byrnes House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + Photos viewed (exterior from northwest; rest interiors). Five-bay brick house built upon stone, two stories with attic on road side, basement fully exposed on creek side; built in two sections (south dated 1750, north later), Georgian brickwork, belt course and water table, roof renewed as original, triangular chimney in south section, large brick fireplace in north section. Photo NW: brick gable end with end chimney and small attic window, stone foundation, five-bay long facade with tall sash and doors.

## Match decision

Top candidate chosen: exact name 'Hale-Byrnes House', score 42.1, dist 22.9 m, area 144.3 m2, clean 8.8 x 16.2 m rectangle (frame 18.8 deg). Road/west facade is u=-4.4, creek/east u=+4.4. Anchor unverified.
Chosen GERS b328ddaf-da28-40a4-99eb-762b94883336 v2, score 42.1, dist 22.9 m,
area 144.3 m2, Overture height 4.655514717102051, name "Hale-Byrnes House",
evidence ['dist 22.9m', "name-sim 1.00 'Hale-Byrnes House'"]. NRHP point [-75.65015737299996, 39.70124925400006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.650500525, 39.70131335), unverified.
No Mapillary used; NPS nomination photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   pent eaves/cornices/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.6 m. Eave 6.0 m, ridge 9.6 m incl. end chimneys to 10.0 (two stories + attic; Overture height 4.66 m too low, not used).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Complexes: only the matched building
is modelled; other contributing buildings are flagged above, not modelled.

## Uncertainties

Anchor unverified; footprint is Overture 2026-12-16.0 as matched. Heights
from photo proportions/storey counts where Overture height is absent or
implausible. Judge review pending (status held).

## Judge reviews

# Judge review — 72000290 Hale-Byrnes House (NJ5, separate critical judge, did not sculpt)

Final scores: 4.0/3.5/3.5/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: Road facade ground floor has one central door; the northwest photo shows two doors among the five bays (two building sections).
footprintProblem: none

Justification: Massing/roof 4.0 — clean two-storey-plus-attic gabled brick block, end chimneys, exposed-basement plinth; proportions match the NW photo. Openings/bays 3.5 — five-bay upper road facade and small offset-feeling attic gable lights are right and regular; ground floor misses the second door, and creek-side upper door/basement windows are inferred. Features 3.5 — belt course, water table and eave band present; triangular south chimney form not expressed. Materials/color 3.5 — Georgian brick palette/texture and dark roof correct; foundation plinth is roof-dark rather than stone. Footprint fit 4.5 — exact-name clean 8.8 x 16.2 m rectangle, model fills it without protrusion beyond steps.
Identity confidence: high — exact name, five-bay form, gable-end chimney/attic window and stone foundation match the photo.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
