---
nrhp_ref: '82002330'
name: Old Post Office
state: delaware
county: new_castle
city: Kirkwood
address: Kirkwood and St. Georges Rd.
gers_id: e2daa00b-3d4e-4b98-8bcb-50dd93407e66
overture_version: 2
status: finished
lon: -75.69644615
lat: 39.570991
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002330
anchor:
  lon: -75.69644615
  lat: 39.570991
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006e4dba2d91ec52c090d2116514c9434068d59ddd90ec52c07123c04417c94340fc8804f893ec52c0e27c451218c943400201214894ec52c0012c973215c943406e4dba2d91ec52c090d2116514c94340
  bbox:
  - -75.6965504
  - 39.5709349
  - -75.6963419
  - 39.5710471
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002330 — Old Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

five-bay, two-story, mansard roof, frame, double house built about 1870... boxed cornice... Cut slate... dormers with ornamental panels... full front porch supported by five chamfered wooden posts... two facade doors... two-over-two sash... one-story additions on two sides. Photo 20: facade+side, wraparound porch, shopfront addition.

## Match decision

Top candidate, name 'Old Post Office' (NRHP spelling 'Old Post Ofice'), 1.3 m; clean 16.5x9.8 m rectangle = main block; porch/additions project beyond footprint per photo. Chosen GERS e2daa00b-3d4e-4b98-8bcb-50dd93407e66 v2, score 62.8,
dist 1.3 m, area 163.5 m2, Overture height 4.413483619689941,
name 'Old Post Office', evidence ['dist 1.3m', "name-sim 0.97 'Old Post Office'"]. NRHP point [-75.69654593299998, 39.57104953700008]
(never the anchor). Anchor = footprint ring vertex-mean
(-75.69644615, 39.570991), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (shingle), trim bands,
   chimneys/dormers/porches as documented.

Heights: eave 6.0 m, total 9.2 m. Eave/cornice 6.0 m, mansard top 9.2 m, chimneys 9.6 m from Photo 20 proportions (two story + mansard); Overture height 4.41 m not total.

## Uncertainties

Side additions partly outside footprint; rear openings inferred; anchor unverified. Unseen elevations follow the documented bay rhythm.

## Stage 5 fix (judge HELD 3.4)

Replaced the shallow hipped roof with a true Second Empire mansard: near-
vertical cut-slate lower slope (0.6 m inset over 2.35 m rise, ~76°, eave
6.0 m to break 8.35 m with trim break moulding), shallow upper slope to a flat
deck at 9.2 m. Dormers enlarged to tall ornamental form (1.25 m wide × 2.15 m
from the cornice, fronts proud of the lower slope on all four sides) with
bracketed-entablature caps and applied ornamental panels below the sash, per
Photo 20. Regression check: five-bay rhythm, porch and shopfront unchanged;
dormers regular on each slope in render. `candidate.gltf` =
`rounds/stage-5.gltf` (cmp-verified).

## Judge reviews

# Judge — 82002330 Old Post Office (separate critical judge, NJ13)

Final scores: 3.0/3.5/3.0/3.5/4.0 = 3.4
Verdict: HELD
Largest discrepancy: The defining steep mansard is approximated as a shallow hipped roof with small dormers, losing the near-vertical slate lower slope and tall ornamental dormers of Photo 20.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — name match 1.3 m, clean 16.5x9.8 m rectangle is the main block; porch/additions project beyond footprint per photo, which is acceptable.
Justification: Five-bay two-story double house, two facade doors, boxed cornice, two chimneys, full front/wraparound porch on five posts and one-story shopfront addition are all modelled with regular bay rhythm. But roof form is the identity feature and reads as hip, not mansard; dormers lack ornamental panels/bracketed entablature, porch lacks arched openings/pierced brackets, and shopfront overlaps the porch zone awkwardly. Light shingle palette is plausible for asbestos-shingle walls. Steepen mansard and enlarge dormers to pass.

## Re-judge — stage 5 (separate judge, NR11)

Re-judge scores: 4.0/3.5/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Porch still lacks the arched openings/pierced brackets of Photo 20 and the shopfront addition overlaps the porch zone; dormer ornament is boxy rather than applied-panel fine detail.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: correct building — name match 1.3 m, clean 16.5x9.8 m rectangle is the main block; porch/additions project beyond footprint per photo.
Justification: Stage-5 fix verified in render (candidate = stage-5.gltf): the shallow hip is replaced by a true Second Empire mansard — near-vertical cut-slate lower slope (~76 degrees, dark slate palette [0.30,0.32,0.36]) with break moulding, shallow upper slope to a flat deck — and dormers are now tall (2.15 m) with bracketed-entablature caps and ornamental panels below the sash, regular on all four slopes. Five-bay rhythm, two facade doors, boxed cornice, two chimneys, wraparound porch on five posts and shopfront are unchanged with no regression; pale asbestos-shingle wall palette [0.82,0.78,0.68] is plausible. Remaining porch/shopfront crudity does not outweigh the corrected identity-defining roof.
