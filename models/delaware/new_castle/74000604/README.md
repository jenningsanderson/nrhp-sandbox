---
nrhp_ref: '74000604'
name: Old Customshouse
state: delaware
county: new_castle
city: Wilmington
address: 6th and King Sts.
gers_id: 6d517083-ec19-4335-b9c0-0ede3737d27f
overture_version: 2
status: finished
lon: -75.5491945
lat: 39.74132396
eave_height_m: 9.4
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000604
anchor:
  lon: -75.5491945
  lat: 39.74132396
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002fdb4e5b23e352c044f57b07e4de4340f79b3f5c28e352c0124bcadde7de43408550eff329e352c0bb59283ee3de4340ed2aa4fc24e352c00b4b9759dfde43402fdb4e5b23e352c044f57b07e4de4340
  bbox:
  - -75.5494356
  - 39.7411911
  - -75.549033
  - 39.741451
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000604 — Old Customshouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate (verified by
`cmp` after final render fixes; stages regenerated from the same script).
Status held, pending independent judge. No Mapillary used; NPS photos sufficient.

## Match decision
Identity confidence: confident — exact name, point-in-footprint. Chosen GERS 6d517083-ec19-4335-b9c0-0ede3737d27f v2,
score 115.0, dist 0.0 m, area 524.5 m2,
Overture height 10.380011558532715, name 'Old Customshouse', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Old Customshouse'"].
NRHP point [-75.54922449699995, 39.74123712100004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5491945, 39.74132396), unverified.

## Evidence
"simple rectangular building measuring fifty-six feet (King Street facade) by eighty (Sixth Street)"; "main floor level is raised on a cut stone base six feet above the King Street level"; west portico "engaged flat pilasters supporting a triangular pediment", centred double door, three windows above; "north and south elevations are identical, composed of five windows"; "hipped roof is in the form of a truncated pyramid"; "heavy cornice with deep dentils"; "Four chimneys" (Text Sec.7); Photos p.1 viewed.

## Model / stages
1. Massing: Raised stone base, two tall storeys, five-bay long elevations, west pedimented front with pilasters/steps, truncated-pyramid hip roof, heavy cornice, four chimneys, white stucco.
2. Openings/features: bays/doors/windows per Sec.7 + photos; unseen elevations follow documented rhythm.
3. Materials/refinement: palette/texture, cornices/bands, chimneys/dormers/portico details as documented; render checked, obvious errors fixed (porch/roof/bracket fixes before stage-3 was saved).

Heights: eave 9.4 m, total 12.4 m (see sculpt.py SPEC note).

## Uncertainties
FOOTPRINT PROBLEM: outline 17.8x29.1 m vs stated 17.1x24.4 m — long dimension ~4.7 m oversize, modelled to footprint; east elevation inferred; anchor unverified.

## Stage 5 fix (NF7)
Plan rebuilt to documented dimensions: 80 ft / 24.4 m long (was 29.2 m footprint stretch) x 56 ft / 17.1 m, centred on the existing sculpt anchor so the model stays rooted in the footprint; five bays respaced evenly (-9.2..9.2 m) on north/south, west pediment/pilasters/steps and east windows moved to the new end walls, hip inset and chimney positions (between 1st-2nd and 4th-5th windows) adjusted to the shorter plan. Footprint outline remains oversize as flagged above; model no longer fills its long axis. Rendered and viewed; candidate = rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge NJ9 — 74000604 Old Customshouse (separate critical judge, did not sculpt)

Final scores: 4.0/4.0/4.0/4.0/2.5 = 3.7
Verdict: HELD
Largest discrepancy: Long dimension is modelled to the oversize footprint (29.2 m) instead of the documented 80 ft / 24.4 m, stretching the five-bay elevations and roof proportions.
footprintProblem: too-big

Justification: Massing/roof 4.0 — raised stone base, two tall storeys, truncated-pyramid hip with intersecting west pediment match Text Sec.7 and Photo p.1, apart from the stretched plan. Openings/bays 4.0 — five evenly spaced windows on north/south, centred west double door with flanking windows and three above, basement openings; regular rhythm, no regression. Features 4.0 — engaged pilasters, pediment, heavy cornice band, steps and four chimneys present; dentils and window-head brackets are simplified. Materials/color 4.0 — white stucco, pale stone base and grey roof match the repainted-white description/photo. Footprint fit 2.5 — outline 17.8x29.1 m versus stated 17.1x24.4 m; modelling to the footprint imports a ~4.7 m long-axis error, below the footprint pass bar despite the high mean.
Identity confidence: confident — exact name "Old Customshouse", point-in-footprint, score 115. Evidence: cached Text Sec.7 and Photos p.1; candidate rendered to judge-scratch-NJ9/74000604-render.png and viewed.

## Re-judge NR7 — 74000604 Old Customshouse (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 4.0/4.0/4.0/4.0/3.5 = 3.9
Verdict: PASS
Largest discrepancy: Overture footprint outline remains oversize on the long axis (29.1 m vs documented 24.4 m), so the correctly-sized model no longer fills its footprint; dentils/window-head brackets remain simplified.
footprintProblem: too-big

Justification: Stage-5 fix verified in sculpt.py and render (judge-scratch-NR7/74000604-render.png, candidate = stage-5 by cmp): plan rebuilt to documented 80 ft/24.4 m x 56 ft/17.1 m centred on sculpt anchor, five bays respaced evenly (-9.2..9.2 m) on north/south, west pediment/pilasters/steps and east windows on new end walls, hip inset and chimneys (between 1st-2nd and 4th-5th windows) adjusted — proportions now match Text Sec.7/Photo p.1, no regularity regression. Massing/roof 4.0 — raised stone base, two tall storeys, truncated-pyramid hip intersecting west pediment. Openings/bays 4.0 — five evenly spaced N/S windows, centred west double door with flanking door-like windows and three above, basement openings. Features 4.0 — engaged pilasters, pediment, heavy cornice band, steps, four chimneys. Materials/color 4.0 — palette scored in sculpt.py: WALL white stucco [0.88,0.86,0.80] TEXTURE stucco, grey roof, pale stone base; beige render walls ignored per brief. Footprint fit 3.5 — model correctly sized and centred/rooted in the named footprint; residual error is the outline's, flagged too-big, not imported into the model as before. Identity: confident — exact name "Old Customshouse", point-in-footprint, score 115.
