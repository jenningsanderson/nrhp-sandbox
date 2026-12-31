---
nrhp_ref: '72000292'
name: Lombardy Hall
state: delaware
county: new_castle
city: Wilmington
address: U.S. 202
gers_id: be8335f7-3064-4461-94e4-e5597644d397
overture_version: 2
status: finished
lon: -75.5445016125
lat: 39.781515825
eave_height_m: 6.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000292
anchor:
  lon: -75.5445016125
  lat: 39.781515825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c04cca93dae252c091a1bec007e44340d2d16009dae252c00848eaf307e44340aee474a3d9e252c09ecb796b05e44340f1c86999d6e252c0c7bab88d06e44340aa752c00d7e252c019f55a1a09e443402c09f599d8e252c049c1ae8108e443405557f43dd9e252c0a0fa07910ce44340b4fa3438dbe252c0d09849d40be44340c04cca93dae252c091a1bec007e44340
  bbox:
  - -75.5446301
  - 39.7814154
  - -75.5443481
  - 39.7816335
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 72000292 — Lombardy Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + Photos pp.1-3 viewed. Stone house c.1750 (Robinson section) with Bedford southern addition (ballroom below, two bedrooms above) creating symmetrical five-bay facade; Brandywine gabbro stone, exterior dimensions 30 by 46 feet, slate roof replaced, most 3-over-9 windows and shutters replaced, modillions restored, chimneys repaired; 1920s stone garage attached to south side built of stone from a demolished barn (large c.1820 portico/wing removed in 19th c.). Photos: two-and-a-half-storey stone block, blank north gable, five-bay east facade with offset door, end chimneys, flat-roofed stone garage at south.

## Match decision

Top candidate chosen: exact name 'Lombardy Hall', score 145.0, dist 0.0 m (point-in-footprint, polygon overlap 1.00), area 298.1 m2. Main block u-8.2..2.4, v-1.3..12.8 (10.6 x 14.1 m, vs text 30x46 ft = 9.1x14.0 m, width incl. eaves/ML slack); south-east block u-5.3..11.0, v-10.2..-1.3 is the attached 1920s garage, modelled low and flagged non-original. Anchor unverified.
Chosen GERS be8335f7-3064-4461-94e4-e5597644d397 v2, score 145.0, dist 0.0 m,
area 298.1 m2, Overture height 4.955081462860107, name "Lombardy Hall",
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Lombardy Hall'"]. NRHP point [-75.5443984540158, 39.78151816796365] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5445016125, 39.781515825), unverified.
No Mapillary used; NPS nomination photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   pent eaves/cornices/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.0 m. Eave 6.4 m, ridge 9.6 m, chimneys to 10.0 (2.5 storeys, Photos; Overture height 4.96 m / 2 floors too low, not used). Garage 3.1 m flat roof.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Complexes: only the matched building
is modelled; other contributing buildings are flagged above, not modelled.

## Uncertainties

Anchor unverified; footprint is Overture 2026-12-16.0 as matched. Heights
from photo proportions/storey counts where Overture height is absent or
implausible. Judge review pending (status held).

## Judge reviews

# Judge review — 72000292 Lombardy Hall (NJ5, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/4.0/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Facade door is centred; both 1973 photos place it off-centre in the five-bay east facade.
footprintProblem: none

Justification: Massing/roof 3.5 — 2.5-storey stone block, slate gable, end chimneys and low flat-roofed south garage all present; main width 10.6 m vs text 30 ft (9.1 m) and the garage slab protrudes far east, dominating the render more than in photos. Openings/bays 3.5 — regular five-bay facade with tall sash and two garage openings; door bay wrong (see above), rear three-bay rhythm invented, small north-gable window added to a largely blank gable. Features 3.5 — modillion cornice with brackets, chimneys and steps present; shutters absent. Materials/color 4.0 — Brandywine gabbro stone palette/texture and slate roof convincing. Footprint fit 4.0 — point-in-footprint, polygon overlap 1.00, exact name; width slack noted above.
Identity confidence: high — exact name, dimensions near 30 x 46 ft, stone five-bay form and attached south garage match photos.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
