---
nrhp_ref: '07001211'
name: Jones, Mack, House
state: south-dakota
county: Hand
city: Miller
address: 315 E 3rd Ave.
gers_id: 0aa2b895-9665-4c93-96ff-b73854164c54
status: finished
held_reason: null
footprint_problem: assumptive
lon: -98.984371275
lat: 44.520837325
eave_height_m: 2.75
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001211
sculpt: sculpt.py
anchor:
  lon: -98.984371275
  lat: 44.520837325
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json top candidate)
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000004ea0e3fefebe58c0b4cbb73eac4246406b6b9fe900bf58c0bad0a634ac424640654fa7e100bf58c0c13d2a59a942464012e456f7febe58c050f81164a94246404ea0e3fefebe58c0b4cbb73eac424640
  bbox: [-98.9844307, 44.5207931, -98.9843119, 44.5208815]
quality:
  verdict: PASS
  score: 3.70
  footprint_fit: 3.0
  massing_roof: 4.0
  openings_bays: 4.0
  features: 4.0
  materials: 3.5
  held_reason: null
  review_status: independent re-judge 4fae2dca-29c0-4802-b48f-d00a88e1c521 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge 8ee955c5-1ec5-4088-a2d0-be4f69180e1d
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 07001211 - Jones, Mack, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` = stage 3; `rounds/stage-{1,2,3}.gltf` saved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, azimuth 45) and visually compared with nomination photos/text. No generic generator, no photo textures. Status: **held** (HELD, mean 3.30, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence

NPS Text PDF Section 7 read; Photos PDF NOT DIGITIZED (1-page placeholder). 1949 two-bedroom Westchester Lustron, dove-gray porcelain-enameled steel 2x2 ft panels, green roof tiles, concrete foundation, 6x12 ft porch cut-out at south gable-end entrance, large picture window left of entrance, two picture windows (one bay) east facade flanked by 4-pane sidelights, north two 6-pane, west picture+6-pane+3-pane+second door, non-contributing garage not modelled.

## Match decision

Top candidate accepted on size convergence: 9.4x9.8 m vs documented 31x35 ft (9.45x10.67 m) Lustron, 4.1 m from NRHP point; second candidate 15.7x12.7 m complex is too large for a Westchester and rejected as neighbouring house/garage complex. No point-in-footprint, hence assumptive. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point. Candidate score 35.9, distance 4.1 m, area 90 m2, evidence ['dist 4.1m'].

## Stages

1 Massing: principal volumes/roofs inside the footprint envelope. 2 Openings/features: documented doors/windows and identity features. 3 Materials/refinement: foundation/trim/sign bands and palette. Form: One-story dove-gray Lustron, N-S gable ridge (eave 2.75, ridge 4.55 m), SE porch cut-out with columns, picture windows with sidelights, green tile roof.

## Gaps / unmodelled

Photos not digitized; fenestration from Section 7 only, porch corner (SE) inferred from south entrance + east facade description; heights typical Lustron/photo-estimated.

## Judge (2026-12-31, independent, agent 8ee955c5-1ec5-4088-a2d0-be4f69180e1d)

Scores massing/roof 3.5, openings/bays 3.5, features 3.5, materials 3.0, footprint fit 3.0; mean 3.30; verdict **HELD**. Largest discrepancy: Porch cut-out is 2.85 m wide vs documented 6 ft (1.83 m) and picture windows have no 4-pane sidelights, the Westchester identity detail; east bay protrudes beyond the assumptive footprint and ashlar texture/horizontal seams do not read as 2x2 ft enameled steel panels, walls render dark gray not dove gray. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

5 Fix round: documented 1.83x3.66 m porch, 4-pane sidelights flanking picture windows, bay front flush inside footprint, plain light dove-gray walls with 0.61 m vertical+horizontal panel seams. Held pending re-judge; stage-3 scores unchanged.

## Stage 5 re-judge (2026-12-31, independent, agent 4fae2dca-29c0-4802-b48f-d00a88e1c521)

Scores massing/roof 4.0, openings/bays 4.0, features 4.0, materials 3.5, footprint fit 3.0; mean 3.70 (stage 3 mean 3.30); verdict **PASS**, publishable true. Build verified: no-arg sculpt.py exit 0, candidate sha256 == rounds/stage-5.gltf. Largest discrepancy: No category below bar. Remaining gaps are evidence limits, not geometry: photos not digitized, porch corner (SE) and heights inferred/typical, footprint assumptive (size convergence, no point-in-footprint) capping footprint fit at 3.0; bay-front sidelights are crowded on the narrow bay face. Full review + fixes in JUDGE.md.

