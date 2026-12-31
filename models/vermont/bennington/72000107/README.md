---
nrhp_ref: '72000107'
name: Equinox House
state: vermont
county: Bennington
city: Manchester
address: Main St.
gers_id: 24727f13-2f3b-453c-aa81-534036d619e8
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stepped end towers,
  multi-level south gables, enclosed bridge and two-story verandas were added, but the historic pair still
  collapses into low flat slabs in the merged resort footprint. Towers are tiny, bridge and tapered-column
  verandas across street elevations are not readable against photos 1-2, and fenestration is slit columns
  against blank walls; sub-mass identity remains approximate.
lon: -73.0729405340909
lat: 43.16236742727273
eave_height_m: 11.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000107
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stepped end towers,
    multi-level south gables, enclosed bridge and two-story verandas were added, but the historic pair
    still collapses into low flat slabs in the merged resort footprint. Towers are tiny, bridge and tapered-column
    verandas across street elevations are not readable against photos 1-2, and fenestration is slit columns
    against blank walls; sub-mass identity remains approximate.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 2.5
footprint_problem: merged resort footprint includes west wings and later Equinox Resort additions; historic
  pair + veranda modelled, sub-mass identity approximate
sculpt: sculpt.py
anchor:
  lon: -73.0729405340909
  lat: 43.16236742727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002d00000070404b57b04452c05bc933d4cd944540a625fb8cb04452c057321180c9944540f99683eab04452c0696ff085c994454022895e46b14452c01c768478c994454010bfac9ab14452c0e690d442c9944540bd1c76dfb14452c0463de9e9c894454081a5040eb24452c00bf72576c8944540759b2622b24452c0583849f3c7944540dabf5719b24452c0537b116dc794454046d26ef4b14452c0dc78c1f1c6944540d53032b7b14452c017ab178dc69445406478ec67b14452c0000d2549c69445402e652a0eb14452c03b9b9f2cc6944540e10f9ab8b04452c0be1d9727c69445403a41f6d5b04452c0bfc7aa52c4944540b394d16dae4452c0136ae10dc4944540659b6560ae4452c060d3de3bc59445405b446f4caa4452c042d4d8b9c49445407f4b00fea94452c048d9c7afc4944540aad0e572a84452c09071207fc49445400bfc975aa54452c04e548039c4944540ede2ec8ca54452c0ceb51e74bf9445403bf9991fa44452c098fe8062bf944540ac3eb214a44452c021f6f873c0944540f44cd477a34452c0d3fc8c66c0944540a63c5f58a34452c037a2201dc394454037001b10a14452c061c5a9d6c2944540d7c9cffca04452c0d68d7747c694454096a9937da14452c0e2c56757c69445407e50bc6fa14452c05952ee3ec79445401f03684aa14452c057ea5910ca944540600c9bb7a04452c08d73e5fdc9944540d223a188a04452c0eab12d03ce944540dcd9571ea44452c0963d096cce944540b29fc552a44452c02d23f59eca944540af8a81bfa94452c06364c91ccb944540dda3ed4ead4452c062c0ed64cb944540e3a8dc44ad4452c0cde67118cc9445407d0ee2b9ad4452c0af9fb426cc944540724cbb3dad4452c0465acfb5d4944540eeac82bdae4452c04083f2e3d4944540b28e99faaf4452c081728005d5944540ca2c8c3eb04452c0b4226aa2cf9445402963d751b04452c07395383cce94454070404b57b04452c05bc933d4cd944540
  bbox:
  - -73.0733724
  - 43.1620906
  - -73.0722982
  - 43.1627509
publishable: false
---

# 72000107 — Equinox House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 304f48a6dba55857cd422e75e7098b6c), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- Two white 3-story clapboard main buildings, long sides parallel to Main St/green, connected by enclosed second-story bridge; north building flat-roofed with stepped wood tower at each end (Sec.7).
- South building (former Taconic/Munson's Tavern) gabled roof in several levels, large west wing; two-story veranda with tapered fluted/square columns across street elevations of both.

## Match decision

matched score 47.7, 9.0m, name 'Equinox Resort'; second candidate is part of same complex. Footprint problem: merged resort footprint includes west wings and later Equinox Resort additions; historic pair + veranda modelled, sub-mass identity approximate.
Anchor = footprint ring vertex-mean (-73.0729405340909, 43.16236742727273), never the NRHP point.
Eave 11.2m, total 16.0m; Overture height None.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 3.5,
footprint_fit 2.5). Largest discrepancy: Historic pair collapses into low flat slabs in the merged resort footprint: north flat roof with stepped end towers, south multi-level gabled roof, enclosed second-story bridge and two-story tapered-column verandas across street elevations are not readable, and fenestration is a few slits against blank walls.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): North building given stepped wood end towers (three tiers + pyramid caps) on its flat roof; south building's gabled roof broken into several gabled levels; enclosed second-story bridge modelled between the buildings with window rows; two-story verandas with tapered columns, entablature slabs and rails on both buildings' street elevations (south building previously had none); regular three-row fenestration on end/side elevations of both buildings and the west wings, with cornice bands. Sub-mass identity in the merged resort footprint remains approximate.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 304f48a6dba55857cd422e75e7098b6c). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
