---
nrhp_ref: 04001428
name: Minor Sod House
state: kansas
county: rawlins
city: McDonald
address: SW 1/4, SW1/4, NW 1/4, SW 1/4, S.20, T.5S, R.36W
gers_id: 050f322c-a4e8-4b7c-b267-61f68c9b6c9d
overture_version: 4
status: finished
held_reason: null
lon: -101.3941245
lat: 39.601424
eave_height_m: 2.44
total_height_m: 3.66
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001428
sculpt: sculpt.py
anchor:
  lon: -101.3941245
  lat: 39.601424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ad84ee92385959c03f1c2444f9cc4340ad84ee92385959c04feb36a8fdcc4340068200193a5959c04feb36a8fdcc4340068200193a5959c03f1c2444f9cc4340ad84ee92385959c03f1c2444f9cc4340
  bbox:
  - -101.394171
  - 39.601357
  - -101.394078
  - 39.601491
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: aafbf1bd-dfc5-4b64-93aa-00ec25b45383
  judge_agent: 8e371bab-1940-432c-9ce6-809441cb9e01
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001428 — Minor Sod House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1907 one-story sod house, rectangular 48x19 ft, length N-S, 24-inch stacked native-sod brick walls, 8-ft eave walls, 12-ft peaked gable end walls extending above sidewalls, gabled roof galvanized corrugated tin (orig. wood shingles), 12-inch eave overhang open soffits, red brick chimney 2 ft above peak about 15 ft from south end. Exterior cement-coated (c.1918), painted 2001; wood-framed stucco lean-to 16x10 ft on east side south end, walls sloping 8 ft to 5.5 ft, same roofing. Nine double-sash windows c.24x57 in. set near outer wall edge (double window west living room), doors centred south gable end and near centre west eave side, screen doors. Root cellar SW separate. B/W Photos PDF viewed: pale cement walls, light metal roof, tall narrow windows.

## Match decision

Assumptive nearest: chosen GERS score 29.9, dist 10.1 m, area 118.9 m2, only candidate. Footprint 14.8x8.0 m matches 48-ft length (14.6 m) and 19-ft main width + 10-ft east lean-to merged into one ML rectangle (8.8 m nominal). Rural address has no road name, so road-match test cannot corroborate; flagged assumptive/identity_held in report. Size/plan convergence is strong.
Chosen GERS `050f322c-a4e8-4b7c-b267-61f68c9b6c9d` v4, score 29.9, dist 10.1 m, area 118.9 m².
Anchor = footprint ring vertex-mean (-101.3941245, 39.601424), never the NRHP point (-101.39396138299998, 39.60134481100005).

## Model / stages / palette / heights

Frame u along 48-ft length (90 deg, u north), v across width (v east positive in local frame after rotation; lean-to placed on +v/south-end quadrant per nomination east side). 1 Massing: main sod block u -7.4..7.4, v -1.8..4.0 (5.8 m = 19 ft, +v west), gable ridge along u, eave 2.44 m (8 ft), peak 3.66 m (12 ft); lean-to u -7.4..-2.5, v -4.0..-1.8 (east, -v) shed roof sloping down. 2 Openings: south gable door + window, west double + single windows, east/north tall narrow windows, lean-to east/south windows. 3 Refinement: red brick chimney near south peak, cement water-table band, door steps. Palette pale cement / galvanized tin roof.

Heights eave 2.44 m / total 3.66 m. Eave 2.44m (8 ft) and total 3.66m (12 ft gable peak) directly from nomination.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 04001428 Minor Sod House (independent judge, 2026-12-31)

Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: East lean-to is merged into the single rectangular footprint and its shed roof/windows read weakly in render; west double-window and door rhythm is sparser than nomination nine tall double-sash windows.
footprintProblem: merged

Evidence: nomination Section 7 + B/W photos in cache-ks1-2 (minor-ph-1..6, render-04001428.png). 1907 sod house 48x19 ft N-S, 8 ft eaves, 12 ft gable peak, galvanized corrugated tin roof, red brick chimney ~15 ft from south end, cement-coated walls, 16x10 ft east lean-to at south end sloping 8 to 5.5 ft, south gable door, west door/double window.
Critique: massing/heights are nomination-exact, long gable + lean-to + chimney placement recognisable, pale cement/tin palette correct. Openings are tall/narrow and regular enough though not all nine read clearly. Assumptive nearest footprint (10.1 m, only candidate) size-converges: 14.8 m length matches 48 ft, width includes lean-to merged.
Regression/detail check: no irregular window invention, chimney correct (not spire), no signage/dormers added. Passes bar mean>=3.5, none<3, footprint>=3 despite merged lean-to flag.
