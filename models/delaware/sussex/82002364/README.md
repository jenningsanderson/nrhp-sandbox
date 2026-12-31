---
nrhp_ref: '82002364'
name: Carlisle House
state: delaware
county: sussex
city: Milford
address: 205 S. Front St.
gers_id: a498431d-3151-4ec0-9dad-8a728f1b445f
overture_version: 1
status: held
lon: -75.425352125
lat: 38.912444975
eave_height_m: 6.2
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002364
anchor:
  lon: -75.425352125
  lat: 38.912444975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000012ac18737db52c0a3a94313cd744340364bb8463adb52c04a021e62cd74434083893f8a3adb52c099c57a59c9744340012ac18737db52c00b9b012ec8744340012ac18737db52c0a3a94313cd744340
  bbox:
  - -75.425448
  - 38.912359
  - -75.4252643
  - 38.9125178
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 69f5baa0-1398-4438-a026-3b667d9e7c99
  judge_agent: e4836605-7cbb-4236-a319-bc27f228e2e3
  fix_agent: 9bf97223-de78-4d27-98a3-3b3978bd5db3
  rejudge_agent: af88a8d6-4a4d-447d-92ba-069531a4882a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002364 — Carlisle House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

2-story 5-bay center-hall frame/aluminum-siding c.1794, gable roof, 3 dormers, 6/6 upper + 6/1 lower sash, center door sidelights/transom, pent roof + pedimented hood on paired Doric columns, corner pilasters, whitewashed interior gable-end chimneys, glass conservatory + modern garage side wings, 2-story rear wing with flat additions. Photo p.1 viewed (front + east garage left, conservatory right).

Match decision: top candidate chosen (score>=34); west neighbour 4ed4b2ea (16.8m, 280m2) and east garage-class 7a1321e6 rejected by distance/size. Front faces south to S.E. Front St (house on north side), rear wing north to river; footprint trapezoid merges main+side wings+rear wing, splits inferred. Anchor unverified.

Identity confidence: moderate-high — nearest footprint, street-side setback consistent with Dawson opposite; no name/address in Overture, merged outline. Chosen GERS a498431d-3151-4ec0-9dad-8a728f1b445f v1,
score 38.1, dist 1.9 m, area 230.8 m2,
Overture height None, sources ['OpenStreetMap'], name None,
evidence ['dist 1.9m']. NRHP point [-75.42524270599995, 38.91247770000007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.425352125, 38.912444975), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 10.3 m. Main eave 6.2/ridge 9.4, chimney tops 10.3 from photo proportions (2-story + dormered gable); no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (judge HELD 3.2)
Largest discrepancy addressed: rear wing narrowed (7.5->6.6 m) and lowered
(eave 6.0->5.4 m, ridge 8.6->7.4 m) so it is subordinate to the main block, with
regular two-floor bays on rear and both sides plus a rear attic window instead
of a blank gable; gable-end attic windows added (photo). Pent roof thinned/
lowered and the pedimented hood shrunk to door width, raised clear of the pent
roof with a trim frieze between, so the 5-bay front rhythm reads; dormers
reduced (1.0x1.25 m) and chimney stacks slimmed (0.95->0.72 m). Regression
check: front bay/shutter regularity unchanged, no undocumented features added.
Render checked: hood/pent separation, smaller dormers/stacks, fenestrated rear
wing all read; remaining triangle artifacts are the PNG painter renderer.
Saved rounds/stage-5.gltf = candidate.gltf.

## Judge reviews

# Judge — 82002364 (separate critical judge, did not sculpt)

Final scores: 3.5/3.0/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Oversized blank rear-wing gable and merged pent-roof/hood geometry obscure the documented 5-bay front rhythm.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Rendered candidate.gltf with pipeline/render_gltf_png.py and compared with cached nomination Text/Photos.

Identity: moderate-high — nearest footprint at 205 S. Front St., street setback consistent, but no Overture name/address and a 4-point trapezoid merging main house, garage, conservatory and rear wing with inferred splits. Main 2-storey 5-bay block, 3 dormers, garage and glass conservatory wings are present and front bay rhythm/shutters are regular; however rear wing renders as a dominant blank gable, side/rear openings are sparse, dormer/window geometry looks distorted in render, and pent roof + pedimented hood merge into an unclear triangular mass over paired columns. Corner pilasters and whitewashed gable-end chimneys present but stacks oversized. White clapboard/dark roof correct.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Merged trapezoid footprint: main/side-wing/rear-wing splits and proportions are inferred, and dormers read undersized vs the photo's large gabled dormers.
footprintProblem: merged
Justification: Stage-5 fixes verified in render+sculpt.py vs nomination photo/text: rear wing narrowed/lowered and fenestrated on rear+both sides with attic window (no longer a dominant blank gable), pent roof thinned and pedimented hood shrunk to door width and separated by a frieze so the regular 5-bay front/shutter rhythm reads, dormers and whitewashed gable-end stacks reduced, gable-end attic windows added; no regression or undocumented features. White clapboard/dark roof, garage and glass conservatory wings correct. Still below pass mean (3.4 < 3.5) on inferred merged-outline splits, so HELD. Identity moderate-high (nearest footprint, 205 S. Front St setback); merged, not wrong-building.
