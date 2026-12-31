---
nrhp_ref: '72000285'
name: New Castle County Court House
state: delaware
county: new_castle
city: New Castle
address: Delaware St., between 2nd and 3rd Sts.
gers_id: 1c072e48-9dc2-43f4-a059-0b627a6b6062
overture_version: 2
status: finished
lon: -75.563629375
lat: 39.6598156625
eave_height_m: 8.2
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000285
anchor:
  lon: -75.563629375
  lat: 39.6598156625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005519219713e452c0c29b7f057ad443406c109ce914e452c0ec962e0e78d44340c07053a813e452c0b256a30d76d44340baf59a1e14e452c02fee505e75d443408b321b6412e452c03c8ed59c72d443401547d4fa11e452c0f57fb33973d44340fef3346010e452c079c663ab70d443406363b9000fe452c0ad0100b672d443405519219713e452c0c29b7f057ad44340
  bbox:
  - -75.5637764
  - 39.6596884
  - -75.5634157
  - 39.6599738
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000285 — New Castle County Court House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate. After render
check, plinth slabs were trimmed to footprint blocks (and, for the Court
House, floating cupola-window segments removed), then all stages were
re-saved so stage-3 still equals candidate. Status held, pending judge.
No Mapillary used; NPS nomination photos sufficient.

## Evidence

"two and one half story, early Georgian style brick building"; central five-bay block, four-bay east wing, five-bay west wing; "deck-on-gable roof is surmounted by an eight-sided, frame cupola" with dome, spire and weathervane; Juliette balcony, corbeled belt course (Sec.7); south-front and west Photos viewed

## Match decision

Top candidate accepted: GERS 1c072e48-9dc2-43f4-a059-0b627a6b6062 v2, score 139.0,
dist 0.0 m, area 381.5 m2, Overture name "New Castle Court House Museum",
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 0.76 'New Castle Court House Museum'"]. Identity confidence: confident.
NRHP point [-75.56360614565718, 39.65981141587135] is never the anchor; anchor is the footprint ring
vertex-mean (-75.563629375, 39.6598156625), unverified.
Footprint problem: none major; front plane straight in footprint though text says central block projects.

## Model / stages / heights

1. Massing: Central block with deck-on-gable roof, octagonal cupola/dome/spire, deck balustrade and Juliette balcony, flanked by lower east (4-bay) and west (5-bay) gabled wings, terrace steps.
2. Openings/features: doors/windows/bays per Section 7 and photos above.
3. Materials/refinement: palette/texture, trim bands, columns/chimneys/
   dormers/balustrades as documented in `sculpt.py`.

Eave 8.2 m, total 15.8 m (see height note in `sculpt.py`).

## Uncertainties

Central projection not in footprint front plane; cupola arcade simplified to octagonal drum; rear fenestration regularised from Sec.7.

## Judge reviews

# Judge — 72000285 (NJ8, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Cupola is a dark conical cap on a plain octagonal drum rather than the white domed open-arcade cupola in photos, and central block does not project from the front plane.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps), against cached NPS nomination text/photos in cache-NC5 and a fresh render of candidate.gltf (judge-scratch-NJ8/72000285.png).

Identity confidence: confident (point-in-footprint, named New Castle Court House Museum, score 139). Massing/roof 3.5: central block flanked by lower east/west wings with deck-on-gable roof and cupola/spire silhouette recognisable vs south-front photo; central projection absent because footprint front is straight. Openings/bays 3.5: central five bays, east four-bay and west five-bay rhythms regular, centre door/balcony door present; rear fenestration regularised. Features 3.5: octagonal cupola, spire/weathervane, deck balustrade, Juliette balcony, belt course and chimneys present; cupola arcade/dome simplified to drum+cone. Materials/color 3.5: brick palette/texture with trim appropriate (render lighting pale/end-on). Footprint fit 3.5: footprint matches three-section plan, only front-projection discrepancy. Meets pass bar exactly (mean 3.5, none<3).
