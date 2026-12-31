---
nrhp_ref: '83001366'
name: Thomas Davis House
state: delaware
county: kent
city: Kenton
address: DE 6
gers_id: deb64add-9534-4676-8c96-3c7fc67e1663
overture_version: 2
status: held
lon: -75.65641916
lat: 39.28662436
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001366
anchor:
  lon: -75.65641916
  lat: 39.28662436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000824ead6301ea52c0daa84e07b2a44340da2be22a05ea52c01c846f50b1a44340157541d804ea52c08a8e8939ada44340be970c1101ea52c048b368f0ada44340824ead6301ea52c0daa84e07b2a44340
  bbox:
  - -75.6565654
  - 39.2865364
  - -75.6563151
  - 39.286683
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4e6d4970-99a8-433b-b68d-cc53d0ad9ec8
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001366 — Thomas Davis House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1323: c.1790 Federal 'brick, 5-bay, 2-story, center-hall', Flemish bond facade five-course belt course, 12/12 first floor 8/12 second, center door six panels five-light transom, Colonial-Revival entrance portico, gable-end interior chimneys; rear wing c.1840 Greek Revival low gable corbelled cornice common bond, low enclosed porch west side of rear wing, open porch rear. Photos NE/SE: 5-bay facade portico, attic windows gable ends, rear wing with tall chimney and enclosed side porch.

MATCH: REASSIGNED, identity medium-low: top ML a5445d07 1190.1m2 score59.3 dist10.7m is merged farm complex (33.8x56.2m), not a house footprint; chosen deb64add 279.6m2 score30.0 dist99.5m, 20.0x13.9m OSM+ML rectangle south of complex = house+rear wing+porches merged, side strips unmodelled. No named candidate; rectangle could be a barn - flagged held, verify identity before publish.
Chosen GERS deb64add-9534-4676-8c96-3c7fc67e1663 v2, score 30.0, dist 99.5 m, area 279.6 m2, Overture height 4.318883419036865, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None, evidence ['polygon-overlap 1.00 of footprint']. NRHP point [-75.65680264687659, 39.28754216636349] (never the anchor).
Anchor = footprint ring vertex-mean (-75.65641916, 39.28662436), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices/chimneys/porches/dormers as documented.

Heights: eave 6.6 m, total 10.4 m. Eave 6.6/ridge 9.6m, chimneys 10.4m from Photos; Overture height 4.32m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring. Footprint problem: merged/oversize rectangle; main block and wing sub-positions inferred, east/west strips unmodelled; identity unverified.

## Stage 5 fix (2026-12-30)
Largest discrepancy is the unverified merged footprint/identity, which
geometry cannot fix — still held, verify identity before relying on
placement. Related judge items fixed: prominent pale shutters on all facade
windows both floors; paired small attic windows in both gable ends; west
enclosed porch rebuilt as the long low pale-sided, shed-metal-roofed porch
running the full west side of the rear wing, with a regular window band and
end door per the SE photo. Render checked: attic window, enclosed porch and
regular bays legible, no irregular-window regression. Candidate copied to
`rounds/stage-5.gltf`.

## Judge reviews

# Judge KJ10 — 83001366 Thomas Davis House (independent, did not sculpt)
Final scores: 3.0/3.0/3.0/3.5/2.0 = 2.9
Verdict: HELD
Largest discrepancy: Model is rooted in an unverified merged 279.6 m2 rectangle 99.5 m away that may not be this house, with main/wing sub-positions inferred and side strips unmodelled.
footprintProblem: merged
Justification: Massing/roof 3.0 — 5-bay 2-storey gabled main block plus lower rear wing in broad form, but wing/enclosed-porch arrangement does not match the long low enclosed side porch in the southeast photo. Openings/bays 3.0 — regular 5-bay facade and centre door coded, but prominent shutters and gable attic windows in photos are missing. Features 3.0 — Colonial-Revival portico, belt course, cornice band and gable-end/rear chimneys present, simplified. Materials/color 3.5 — brick palette/texture and dark roof plausible (renderer tan default noted). Footprint fit 2.0 — oversize merged rectangle, identity unverified, east/west strips unmodelled; pass gate fails on footprint and mean.
Identity: Unsure / medium-low — no named candidate; chosen rectangle south of a merged farm complex could be another building/barn, verify identity before relying on placement.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.0 = 3.2
Verdict: HELD
Largest discrepancy: Model remains rooted in an unverified merged 279.6 m2 rectangle 99.5 m from the NRHP point that may not be this house, with main/wing sub-positions inferred and side strips unmodelled.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf; rendered both obliques and compared with cache-K8 NE/SE photos and text. Stage-5 geometry fixes addressed the secondary judge items: prominent pale shutters on all facade windows both floors, paired small attic windows in both gable ends, and the west enclosed porch rebuilt as a long low pale-sided shed-roofed porch with a regular window band and end door per the SE photo; no irregular-window regression and no complexity without evidence. Massing/openings/features/materials each 3.5 — 5-bay 2-story brick main block, centre portico, belt course, gable-end and rear chimneys, lower rear wing and enclosed porch now match the photos in broad form. Footprint fit stays 2.0 and identity scrutiny fails the gate: identity is unverified/medium-low, there is no named candidate, the chosen rectangle south of a merged farm complex could be another building or barn, and no new identity evidence was supplied at stage 5, so geometry improvements cannot make it pass; verify identity before relying on placement.
Identity confidence: medium-low / unsure — unverified merged footprint.
