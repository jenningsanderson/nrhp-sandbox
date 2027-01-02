---
nrhp_ref: '78002558'
name: Hyde County Courthouse
state: south-dakota
county: Hyde
city: Highmore
address: 412 Commercial St., SE
gers_id: c0bfc02a-f631-434b-ad70-000c6ff60596
status: held
held_reason: "held: stage-5 mean 3.20 below 3.5 pass bar; tan hip roof/attic windows and blank centre-projection windows remain"
footprint_problem: assumptive
lon: -99.4394590375
lat: 44.5164776625
eave_height_m: 10.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002558
sculpt: sculpt.py
anchor:
  lon: -99.4394590375
  lat: 44.5164776625
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 3
  footprint_wkb_hex: 01030000000100000009000000bc07e8be1cdc58c0678aef7a1f4246408a157f2521dc58c0f011d66b1f4246406cb7b82121dc58c015ac71361d4246408a88ac7f21dc58c0eb2cc4341d424640a1ca7a7b21dc58c0b16202c81a424640ba82120b21dc58c04622d9c81a424640d1c4e00621dc58c041e1a24918424640988d29b31cdc58c0b859bc5818424640bc07e8be1cdc58c0678aef7a1f424640
  bbox: [-99.4395446, 44.5163662, -99.4392517, 44.5165857]
quality:
  verdict: HELD
  score: 3.20
  footprint_fit: 3.0
  massing_roof: 3.5
  openings_bays: 3.0
  features: 3.5
  materials: 3.0
  held_reason: "held: stage-5 mean 3.20 below 3.5 pass bar; tan hip roof/attic windows and blank centre-projection windows remain"
  review_status: independent re-judge 4fae2dca-29c0-4802-b48f-d00a88e1c521 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 78002558 - Hyde County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth 180) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **held** (HELD, mean 3.00, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence

NPS Text PDF description read; Photos PDF viewed (west front facing east). 1911 Neoclassical Revival, two story + high basement, light-gray Indiana limestone, sandstone basement, rectangular, centre projects on each facade, west front two unfluted Doric columns + two square supports carrying pediment (1911-Hyde County tympanum), modillion cornice, attic above, symmetrical flat-topped windows, central 2nd-floor west Palladian window, modern metal entry doors with transom/pediment, copper-covered art-glass dome not visible from street.

## Match decision

Top candidate accepted: only candidate within 200 m, 4.2 m from NRHP point, 23.2x24.3 m, Overture height 8.50 m; west central projection in outline matches documented projecting centre/portico on west front facade. No point-in-footprint, hence assumptive. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 35.8, distance 4.2 m, area 528 m2, evidence ['dist 4.2m'].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: Limestone block (basement+2 stories, eave 10.2, pediment 12.6 m), west Doric portico/pediment, Palladian centre window, attic/low roof + small dome, symmetrical bays.

## Gaps / unmodelled

Roof/dome form behind pediment inferred (not visible in photo); bay counts from photo/text symmetry; rear 1972 entry not modelled.

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 3.5, openings/bays 3.0, features 3.0, materials 2.5, footprint fit 3.0; mean 3.00; verdict **HELD**. Largest discrepancy: Invented black conical dome (13.6 m, above pediment) is prominently street-visible, contradicting 'can not be seen from the street' and copper material; high basement renders near-black instead of sandstone, Palladian is a single arch, and six invented N/S pilasters replace the documented single centre projection per facade. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

5 Fix round: low copper dome below pediment sightline (no black cone), sandstone basement, true three-part Palladian, entry pediment/transom, centre projections only (pilasters removed), modillion rows. Held pending re-judge; stage-3 scores unchanged.

## Stage 5 re-judge (2026-12-31, independent, agent 4fae2dca-29c0-4802-b48f-d00a88e1c521)

Scores massing/roof 3.5, openings/bays 3.0, features 3.5, materials 3.0, footprint fit 3.0; mean 3.20 (stage 3 mean 3.00); verdict **HELD**, publishable false. Build verified: no-arg sculpt.py exit 0, candidate sha256 == rounds/stage-5.gltf. Largest discrepancy: Roof/attic treatment: large tan sandstone-material hip roof behind the cornice dominates aerial/east views and attic windows are absent, while N/S/E centre-projection windows do not read in renders (blank centre strips). Low copper-patina dome (to 11.8 m, below 12.6 m pediment) correctly replaces the black cone, but roof colour/form behind parapet remains inferred. Full review + fixes in JUDGE.md.

