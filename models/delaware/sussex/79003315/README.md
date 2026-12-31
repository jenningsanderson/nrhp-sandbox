---
nrhp_ref: '79003315'
name: Harmon, Isaac, Farmhouse
state: delaware
county: sussex
city: Millsboro
address: CR 312A
gers_id: 1fddbdf4-821e-4dbf-a77f-b3358fcbede6
overture_version: 2
status: finished
lon: -75.1982705375
lat: 38.598878925
eave_height_m: 5.7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003315
anchor:
  lon: -75.1982705375
  lat: 38.598878925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e6f74729b2cc52c00af65fe7a64c4340fab3c46fafcc52c02885d448a64c43408e45894cafcc52c05d0828c3a74c4340657e24dbafcc52c0757808e3a74c43407171f9b4afcc52c0032db87aa94c43404606b98bb0cc52c0505436aca94c4340dbf3a1b0b0cc52c0921bea1ca84c4340e6c93505b2cc52c00ff5166aa84c4340e6f74729b2cc52c00af65fe7a64c4340
  bbox:
  - -75.1983741
  - 38.5988246
  - -75.1981994
  - 38.598928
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
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 29907a9d-62ce-437f-a64f-efed83edde55
  judge_agent: 90ed14ce-d5d2-47a7-b9ee-fb05cd128dd4
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003315 — Harmon, Isaac, Farmhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge. Status held (unjudged).

## Evidence

Text Sec.7 (Isaac Harmon Farmhouse, S-751): 1840s 'four-bay, single-pile residence... exterior walls are covered with clapboard and all the windows on the main facade possess shutters, panelled on the first floor and louvered on the second. The original windows are 6/6 double-hung sashes. The roof, covered with corrugated metal, is pierced by interior end brick chimneys. The roof features a box cornice that is decorated with medallions and supported by brackets. The facade porch spans three bays and is supported by turned columns.' East side of CR 312A. Photos PDF not digitized; photo embedded in Text PDF p.5 (view to northeast) viewed: white two-story four-bay facade, dark shutters, three-bay porch, end chimneys, small shed east (not modelled).

## Match decision

Top candidate chosen: score 38.3, dist 1.7 m, area 98.4 m2, residential/house, Overture height 5.24 m consistent with two-story eave; next candidates are small sheds (score <=8.2). Footprint in frame u ESE -8deg: main single-pile block u-8.4..6.3 x v-5.1..0.0 plus rear ell u-1.2..3.3 x v0..5.3.
Chosen GERS 1fddbdf4-821e-4dbf-a77f-b3358fcbede6 v2, score 38.3, dist 1.7 m, area 98.4 m2, Overture height 5.243277072906494, name None, evidence ['dist 1.7m']. NRHP point [-75.19829685299999, 38.59892037100008] (never the anchor). Anchor = footprint ring vertex-mean (-75.1982705375, 38.598878925), unverified. No Mapillary used; NPS text/photo sufficient.

## Model / stages / heights

Two-story clapboard main block eave 5.7/ridge 8.3 corrugated-metal roof, four-bay south facade with shuttered 6/6 sash both floors, three-bay turned-column porch, box cornice with brackets, interior-end brick chimneys to 9.2; two-story rear ell eave 5.0/ridge 7.2 with sash windows.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Materials/refinement: palette/texture (clapboard), trim bands, cornices/chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 5.7 m, total 9.2 m. Eave 5.7/ridge 8.3 m, chimneys 9.2 m from photo proportions + Overture height 5.24 m near eave.

## Uncertainties

Rear ell height/windows inferred from footprint (not described; may be later addition); porch bay span (west three bays) from photo; shutter panels modelled as dark side panels, medallions not modelled.

## Judge reviews

# Judge review — 79003315 Harmon, Isaac, Farmhouse (independent judge, did not sculpt)
Final scores: 4.0/3.5/3.5/4.0/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Rear ell height/windows are inferred from the footprint only (undescribed in nomination), and cornice medallions are omitted.
footprintProblem: none
Justification: Massing/roof 4.0 — two-story single-pile main block + rear ell, gable roofs and interior-end chimneys match Sec.7 and the embedded Text photo. Openings/bays 3.5 — four shuttered 6/6 bays both floors on facade, regular rhythm; end/rear windows sparse but plausible. Features 3.5 — three-bay turned-column porch, box cornice with brackets; medallions and shutter panel/louver distinction simplified. Materials/color 4.0 — white clapboard, light corrugated-metal roof, dark shutters/chimneys. Footprint fit 4.0 — main block + ell fills the 98.4 m2 footprint closely.
Identity: Confident — top candidate 1.7 m from NRHP point, two-story house form/height consistent, next candidates are small sheds.
