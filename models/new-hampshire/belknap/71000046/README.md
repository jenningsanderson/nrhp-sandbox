---
nrhp_ref: 71000046
name: Belknap--Sulloway Mill
state: new-hampshire
county: belknap
city: Laconia
address: Mill St.
gers_id: 4807b6f0-3c93-4d42-b30e-af1a2ba8f0c5
overture_version: 2
status: finished
held_reason: null
lon: -71.468500857
lat: 43.527592936
eave_height_m: 10.4
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000046
sculpt: sculpt.py
anchor:
  lon: -71.468500857
  lat: 43.527592936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b0332a15f9dd51c07a96d69585c3454063f20698f9dd51c09b406c448bc345405c430477fbdd51c042b3ebde8ac34540f64ce5a3fbdd51c04dff48c78bc345400eba298afcdd51c01e4d9aab8bc345406d3590d3fcdd51c0b91160a28bc34540ba00eabcfcdd51c001964b998ac34540a75e12c2fedd51c0a2a7b7f589c345405a7f4b00fedd51c0dfff22c385c34540a895f892fcdd51c0cd1e680586c3454067a66a71fcdd51c08159468f84c34540f030ed9bfbdd51c0878c47a984c345400f7b46c7fadd51c08cbf48c384c34540eb1791cdfadd51c0f789a82e85c34540b0332a15f9dd51c07a96d69585c34540
  bbox:
  - -71.4686742
  - 43.5274829
  - -71.4683278
  - 43.5277032
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000046 — Belknap--Sulloway Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Text + Photos viewed: 1823/28 brick textile mill (Belknap-Sulloway), 3 stories + attic monitor roof, bell cupola reproduction with original bell, chimneys at roof ends in 1859 view, central stair tower altered with door each story pre-1875, regular multi-light sash bays, granite sills, later turbine power house at rear (inside footprint north projection, modelled low). Photo exterior: 4+4 bays flanking tower, monitor windows, cupola/weathervane.

## Match decision

Confident: 4807b6f0 score133.2 point-in-footprint, OSM name 'Belknap Mill', area475.9m2. Busiel mill across river is separate candidate f84992c0 (see 71000047).
Chosen GERS `4807b6f0-3c93-4d42-b30e-af1a2ba8f0c5` v2, score 133.2, dist 0.0 m,
area 475.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.468500857, 43.527592936), never the NRHP point
(-71.46856759399998, 43.52759764600006).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at 13°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.

Heights eave 10.4 m / total 13.6 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

## Judge reviews

# Judge review — 71000046 Belknap--Sulloway Mill
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Remove/regularize seventh front bay at east edge so tower is flanked by documented 4+4 bays.
footprintProblem: none
Three-story brick mill, monitor roof, central stair tower and low rear power house match text/photo and named footprint.
Regular multi-light sash rhythm is good on both long elevations and monitor; tower doors/windows stacked correctly.
Bell cupola with finial and end chimneys capture silhouette; cupola is solid rather than open belfry.
OSM name and point-in-footprint identity confident; footprint fit 5.
